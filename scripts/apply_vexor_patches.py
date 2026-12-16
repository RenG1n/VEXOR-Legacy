#!/usr/bin/env python3
"""Apply deterministic VEXOR Legacy branding and SDK compatibility fixes."""

from pathlib import Path
import re
import sys

if len(sys.argv) != 2:
    raise SystemExit("usage: apply_vexor_patches.py PATH_TO_UPSTREAM_ROOT")

root = Path(sys.argv[1])
main_path = root / "Amethyst/Amethyst/ui/MainController.m"
delegate_path = root / "Amethyst/Amethyst/AppDelegate.m"
project_path = root / "Amethyst/Amethyst.xcodeproj/project.pbxproj"
common_path = root / "basebins/libjailbreak/include/common.h"
credits_path = root / "Amethyst/Amethyst/ui/CreditsController.m"

main = main_path.read_text(encoding="utf-8")
branding = {
    '    initSubview(mainTitle, [UILabel createLabel:@"Amethyst" size:56.0f bold:YES align:NSTextAlignmentCenter]);':
    '    initSubview(mainTitle, [UILabel createLabel:@"VEXOR" size:56.0f bold:YES align:NSTextAlignmentCenter]);',
    '    initSubview(mainSubtitle, [UILabel createLabel:@"iOS 12-13 jailbreak by @staturnzdev" size:12 bold:NO align:NSTextAlignmentCenter]);':
    '    initSubview(mainSubtitle, [UILabel createLabel:@"VEXOR Legacy | iPhone 6 | Experimental" size:12 bold:NO align:NSTextAlignmentCenter]);',
}
for old, new in branding.items():
    if old not in main:
        raise SystemExit(f"expected upstream branding line not found: {old}")
    main = main.replace(old, new, 1)

install_options = re.compile(r"uint32_t get_install_options\(void\) \{.*?\n\}", re.DOTALL)
replacement = (
    "uint32_t get_install_options(void) {\n"
    "    // VEXOR Legacy installs both package managers on a fresh bootstrap.\n"
    "    return JB_FLAG_INSTALL_SILEO | JB_FLAG_INSTALL_ZEBRA;\n"
    "}"
)
main, count = install_options.subn(replacement, main, count=1)
if count != 1:
    raise SystemExit("could not locate exactly one get_install_options() implementation")
main_path.write_text(main, encoding="utf-8")

delegate = delegate_path.read_text(encoding="utf-8")
delegate_replacements = {
    'setValue:@"amethyst" forKey:@"init"': 'setValue:@"vexor-legacy" forKey:@"init"',
}
for old, new in delegate_replacements.items():
    if old not in delegate:
        raise SystemExit(f"expected AppDelegate setting not found: {old}")
    delegate = delegate.replace(old, new, 1)
delegate_path.write_text(delegate, encoding="utf-8")

project = project_path.read_text(encoding="utf-8")
if "com.staturnz.amethyst" not in project:
    raise SystemExit("upstream bundle identifier not found")
project = project.replace("com.staturnz.amethyst", "com.vexor.legacy")
product_line = 'PRODUCT_NAME = "$(TARGET_NAME)";'
if project.count(product_line) != 2:
    raise SystemExit("expected exactly two target PRODUCT_NAME settings")
project = project.replace(product_line, "PRODUCT_NAME = VEXOR;")
project_path.write_text(project, encoding="utf-8")

credits = credits_path.read_text(encoding="utf-8")
credit_line = '        addCredit("VEXOR Legacy", "Fork, integration and build", "https://github.com/RenG1n/VEXOR-Legacy"),'
if 'addCredit("VEXOR Legacy"' not in credits:
    anchor = "    self.tableData = @[\n"
    if anchor not in credits:
        raise SystemExit("could not find credits table insertion point")
    credits = credits.replace(anchor, anchor + credit_line + "\n", 1)
    credits_path.write_text(credits, encoding="utf-8")

common = common_path.read_text(encoding="utf-8")
if "#include <mach/mach.h>" not in common:
    anchor = "#include <stdlib.h>\n"
    if anchor not in common:
        raise SystemExit("could not locate include anchor in libjailbreak common.h")
    common = common.replace(anchor, anchor + "#include <mach/mach.h>\n", 1)
    common_path.write_text(common, encoding="utf-8")

# Re-read files from disk: verification must test the actual patched tree.
main = main_path.read_text(encoding="utf-8")
delegate = delegate_path.read_text(encoding="utf-8")
project = project_path.read_text(encoding="utf-8")
common = common_path.read_text(encoding="utf-8")
credits = credits_path.read_text(encoding="utf-8")

checks = {
    "VEXOR title": 'createLabel:@"VEXOR"' in main,
    "VEXOR subtitle": 'VEXOR Legacy | iPhone 6 | Experimental' in main,
    "automatic Sileo and Zebra": "return JB_FLAG_INSTALL_SILEO | JB_FLAG_INSTALL_ZEBRA;" in main,
    "valid default theme asset": 'self.themeName = @"Amethyst";' in delegate,
    "VEXOR config marker": 'setValue:@"vexor-legacy" forKey:@"init"' in delegate,
    "VEXOR bundle identifier": "com.vexor.legacy" in project and "com.staturnz.amethyst" not in project,
    "VEXOR product name": project.count("PRODUCT_NAME = VEXOR;") == 2,
    "VEXOR credits entry": 'addCredit("VEXOR Legacy"' in credits,
    "Mach declarations": "#include <mach/mach.h>" in common,
}
failed = [name for name, ok in checks.items() if not ok]
if failed:
    raise SystemExit("verification failed: " + ", ".join(failed))
print("Applied and verified: " + ", ".join(checks))
