#!/usr/bin/env python3
"""Apply deterministic VEXOR Legacy customizations to the pinned Amethyst source."""

from pathlib import Path
import re
import sys

if len(sys.argv) != 2:
    raise SystemExit("usage: apply_vexor_patches.py PATH_TO_MainController.m")

source_path = Path(sys.argv[1])
source = source_path.read_text(encoding="utf-8")

branding = {
    '    initSubview(mainTitle, [UILabel createLabel:@"Amethyst" size:56.0f bold:YES align:NSTextAlignmentCenter]);':
    '    initSubview(mainTitle, [UILabel createLabel:@"VEXOR" size:56.0f bold:YES align:NSTextAlignmentCenter]);',
    '    initSubview(mainSubtitle, [UILabel createLabel:@"iOS 12-13 jailbreak by @staturnzdev" size:12 bold:NO align:NSTextAlignmentCenter]);':
    '    initSubview(mainSubtitle, [UILabel createLabel:@"VEXOR Legacy | iPhone 6 | Experimental" size:12 bold:NO align:NSTextAlignmentCenter]);',
}

for old, new in branding.items():
    if old not in source:
        raise SystemExit(f"expected upstream branding line not found: {old}")
    source = source.replace(old, new, 1)

install_options = re.compile(
    r"uint32_t get_install_options\(void\) \{.*?\n\}",
    re.DOTALL,
)
replacement = (
    "uint32_t get_install_options(void) {\n"
    "    // VEXOR Legacy installs both package managers on a fresh bootstrap.\n"
    "    return JB_FLAG_INSTALL_SILEO | JB_FLAG_INSTALL_ZEBRA;\n"
    "}"
)
source, count = install_options.subn(replacement, source, count=1)
if count != 1:
    raise SystemExit("could not locate exactly one get_install_options() implementation")

if "createLabel:@\"VEXOR\"" not in source:
    raise SystemExit("VEXOR title verification failed")
if "return JB_FLAG_INSTALL_SILEO | JB_FLAG_INSTALL_ZEBRA;" not in source:
    raise SystemExit("Sileo + Zebra selection verification failed")

source_path.write_text(source, encoding="utf-8")
print("Applied VEXOR branding and automatic Sileo + Zebra selection.")
