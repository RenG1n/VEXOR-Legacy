# VEXOR Legacy

A legacy-device jailbreak project based on the Amethyst codebase, customized for the VEXOR identity and iPhone 6 target.

## Target
- Device: iPhone 6 (iPhone7,2), Apple A8, arm64
- Firmware target: iOS 12.5.8
- Bootstrap: Procursus
- Package managers: Sileo + Zebra (both selected automatically on a fresh bootstrap)

## Development status
**Stage 1 — source customization and CI build.** The build workflow checks out a pinned upstream revision, applies deterministic VEXOR customizations from `scripts/apply_vexor_patches.py`, and attempts to produce an unsigned IPA. A successful build proves compilation only; it does not prove jailbreak reliability on physical hardware.

Upstream source: https://github.com/staturnzz/amethyst  
Pinned revision: `61ce86d7d3f00e5395f4d42bebda0e5dce04946a`

The upstream project is MIT-licensed. Its copyright and license are preserved in `UPSTREAM-LICENSES/Amethyst-MIT.txt`. Third-party components and bundled packages have separate licensing and redistribution terms that must be checked before publishing release binaries.

## Build
Open **Actions → VEXOR Legacy CI → Run workflow**. The workflow runs on a macOS GitHub-hosted runner and uploads an unsigned IPA artifact when successful.

The IPA is unsigned. It must be signed through an appropriate sideloading method before installation. No Apple signing certificates, provisioning profiles, or private keys are stored here.

## Compatibility and safety
This is experimental software. Do not assume compatibility until tested on the exact device and firmware. Keep a recoverable backup and understand the restore process before testing. The project does not guarantee recovery from device or filesystem failures.

Never commit Apple credentials, certificates, private keys, device identifiers, or other secrets.
