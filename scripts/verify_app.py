#!/usr/bin/env python3
"""Validate the built VEXOR app before packaging it into an IPA."""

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

minimum = info.get("MinimumOSVersion")
try:
    minimum_tuple = tuple(int(part) for part in str(minimum).split("."))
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

for resource in ("sileo.deb", "zebra.deb", "bootstrap-1500.tar.lzfse"):
    matches = [path for path in app.rglob(resource) if path.is_file() and path.stat().st_size > 0]
    checks[f"embedded {resource}"] = bool(matches)

for name, passed in checks.items():
    print(f"[{'PASS' if passed else 'FAIL'}] {name}")

failed = [name for name, passed in checks.items() if not passed]
if failed:
    raise SystemExit("VEXOR app validation failed: " + ", ".join(failed))

print("VEXOR app bundle passed all pre-package checks.")
