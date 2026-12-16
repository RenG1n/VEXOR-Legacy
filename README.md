# VEXOR Legacy

A legacy-device jailbreak project based on the Amethyst codebase, with a custom VEXOR identity and installation defaults.

## Target device
- iPhone 6 (iPhone7,2), Apple A8, arm64
- iOS 12.5.8
- Procursus bootstrap
- Sileo and Zebra are intended to be installed together

## Development status
**Stage 0 — upstream build pipeline validation.** The first CI workflow builds the pinned upstream Amethyst revision as an unmodified baseline. This verifies the macOS/Xcode build environment before VEXOR-specific source changes are applied. The resulting artifact is diagnostic, not a VEXOR-branded release.

Upstream source: https://github.com/staturnzz/amethyst  
Pinned revision: `61ce86d7d3f00e5395f4d42bebda0e5dce04946a`

The upstream project is licensed under MIT. Preserve its license and attribution. Audit third-party components and package licenses separately before redistribution.

## Build
GitHub Actions uses a macOS runner with Xcode. Start the workflow from **Actions → VEXOR Legacy CI → Run workflow**. The unsigned IPA is uploaded as a diagnostic artifact if the build succeeds.

No Apple signing certificate, provisioning profile, or private signing key belongs in this repository. An unsigned IPA must be signed through an appropriate sideloading method before installation.

## Safety and compatibility
This project is experimental. Successful compilation does not prove that the jailbreak works on a physical iPhone 6 running iOS 12.5.8. Test only after reviewing changes and understanding restore/recovery risks.

Never commit Apple account credentials, certificates, private keys, device identifiers, or other secrets.
