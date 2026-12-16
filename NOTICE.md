# Third-party notices

## Amethyst

VEXOR Legacy currently applies deterministic customizations to the upstream Amethyst source at commit
`61ce86d7d3f00e5395f4d42bebda0e5dce04946a`.

- Upstream repository: https://github.com/staturnzz/amethyst
- Copyright: (c) 2026 staturnz
- License: MIT
- The upstream license text is preserved in [Amethyst-MIT.txt](UPSTREAM-LICENSES/Amethyst-MIT.txt).

The Amethyst source is fetched by CI at the pinned revision rather than copied into this repository.
VEXOR-specific source transformations are maintained in `scripts/apply_vexor_patches.py`.

## Bundled packages

The upstream project includes binary packages such as Sileo, Zebra, libswift, and Procursus bootstrap archives.
Their authors, versions, licenses, and redistribution terms must be verified independently before publishing
a VEXOR release IPA. A successful CI artifact is not automatically cleared for redistribution.
