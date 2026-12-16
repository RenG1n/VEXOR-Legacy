#!/usr/bin/env python3
"""Validate the built VEXOR app and its embedded bootstrap packages."""

from pathlib import Path
import plistlib
import subprocess
import sys

if len(sys.argv) != 2:
    raise SystemExit("usage: verify_app.py PATH_TO_APP")

app = Path(sys.argv[1]).resolve()
if not app.is_dir() or app.suffix != ".app":
    raise SystemExit(f"app bundle not found: {app}")

plist_path = app / "Info.plist"
if not plist_path.is_file():
    raise SystemExit("Info.plist is missing from the built app")

with plist_path.open("rb") as stream:
    info = plistlib.load(stream)

checks = {}
checks["bundle identifier"] = info.get("CFBundleIdentifier") == "com.vexor.legacy"
checks["display name"] = info.get("CFBundleDisplayName") == "VEXOR Legacy"
checks["bundle name"] = info.get("CFBundleName") == "VEXOR"
checks["executable name"] = info.get("CFBundleExecutable") == "VEXOR"
checks["app bundle name"] = app.name == "VEXOR.app"

minimum = info.get("MinimumOSVersion")
try:
    minimum_parts = tuple(int(part) for part in str(minimum).split("."))
    minimum_tuple = (minimum_parts + (0, 0))[:2]
    checks["iOS 12 deployment target"] = minimum_tuple <= (12, 0)
except (TypeError, ValueError):
    checks["iOS 12 deployment target"] = False

executable_name = info.get("CFBundleExecutable")
binary = app / executable_name if executable_name else None
checks["main executable"] = bool(binary and binary.is_file() and binary.stat().st_size > 0)

if checks["main executable"]:
    result = subprocess.run(
        ["/usr/bin/lipo", "-archs", str(binary)],
        check=False,
        capture_output=True,
        text=True,
    )
    architectures = result.stdout.split()
    checks["arm64 architecture"] = result.returncode == 0 and "arm64" in architectures
else:
    checks["arm64 architecture"] = False

def find_resource(name):
    matches = [p for p in app.rglob(name) if p.is_file() and p.stat().st_size > 0]
    return matches[0] if len(matches) == 1 else None

checks["embedded bootstrap-1500.tar.lzfse"] = find_resource("bootstrap-1500.tar.lzfse") is not None

for package in ("sileo.deb", "zebra.deb"):
    path = find_resource(package)
    checks[f"embedded {package}"] = path is not None
    if path is None:
        checks[f"valid {package} metadata"] = False
        continue

    result = subprocess.run(
        ["dpkg-deb", "--field", str(path), "Package"],
        check=False, capture_output=True, text=True,
    )
    package_name = result.stdout.strip()
    checks[f"valid {package} metadata"] = result.returncode == 0 and bool(package_name)

    arch_result = subprocess.run(
        ["dpkg-deb", "--field", str(path), "Architecture"],
        check=False, capture_output=True, text=True,
    )
    architecture = arch_result.stdout.strip()
    checks[f"{package} architecture"] = (
        arch_result.returncode == 0
        and architecture in {"iphoneos-arm", "iphoneos-arm64", "arm64", "all"}
    )

for name, passed in checks.items():
    print(f"[{'PASS' if passed else 'FAIL'}] {name}")

failed = [name for name, passed in checks.items() if not passed]
if failed:
    raise SystemExit("VEXOR app validation failed: " + ", ".join(failed))

print("VEXOR app bundle and embedded package metadata passed validation.")
