# VEXOR Legacy

A legacy-device jailbreak project based on the Amethyst codebase, customized for the VEXOR identity and iPhone 6 target.

## Target
- Device: iPhone 6 (iPhone7,2), Apple A8, arm64
- Firmware target: iOS 12.5.8
- Bootstrap: Procursus
- Package managers: Sileo + Zebra (both selected automatically on a fresh bootstrap)
- Exploit preference: upstream Amethyst selects Trigon by default when the device reports it as recommended; A8 is not excluded by the upstream Trigon support check. Existing saved exploit preferences may be retained.
- Default background: the bundled Amethyst theme is retained temporarily so the app does not reference a missing VEXOR image asset; custom VEXOR artwork is a later stage.

## Development status
**Stage 1 — source customization and CI build.** The workflow checks out a pinned upstream revision, applies deterministic VEXOR customizations, builds the bootstrap components, compiles the iOS app, validates its bundle metadata and embedded package archives, and attempts to produce an unsigned IPA.

CI checks are not a substitute for testing on a physical iPhone 6 running iOS 12.5.8. A successful build proves that the artifacts compile and pass static packaging checks; it does not prove that the exploit, bootstrap, package managers, or re-jailbreak flow work reliably on-device.

Upstream source: https://github.com/staturnzz/amethyst  
Pinned revision: `61ce86d7d3f00e5395f4d42bebda0e5dce04946a`

The upstream project is MIT-licensed. Its copyright and license are preserved in `UPSTREAM-LICENSES/Amethyst-MIT.txt`. Third-party components and bundled packages have separate licensing and redistribution terms that must be checked before publishing release binaries.

## Build
Open **Actions → VEXOR Legacy CI → Run workflow**. The workflow runs on a macOS GitHub-hosted runner and uploads an unsigned IPA artifact when successful.

The IPA is unsigned. It must be signed through an appropriate sideloading method before installation. No Apple signing certificates, provisioning profiles, or private keys are stored here.

## Compatibility and safety
This is experimental software. Do not assume compatibility until tested on the exact device and firmware. Keep a recoverable backup and understand the restore process before testing. The project does not guarantee recovery from device or filesystem failures.

Never commit Apple credentials, certificates, private keys, device identifiers, or other secrets.
