# Eggkeep logo files

The drawings (SVG), pictures (PNG and ICO) and design tokens of **Eggkeep** (*biometric- and PIN-gated passkeys and secrets for the Linux desktop*).

## Directory Structure

```text
logo/
├── README.md                      # This overview
├── svg/                           # The master and the ten drawings made from it
│   ├── eggkeep-mark.svg           # Primary waving penguin + egg mark (transparent)
│   ├── eggkeep-mark-no-egg.svg    # Original waving penguin mark without egg (transparent)
│   ├── eggkeep-tile.svg           # Square #248de0 app icon tile
│   ├── eggkeep-logo.svg           # The master: square #248de0 stacked badge
│   ├── eggkeep-stacked-navy.svg   # Stacked mark + navy wordmark (transparent)
│   ├── eggkeep-stacked-white.svg  # Stacked mark + white wordmark (transparent)
│   ├── eggkeep-horizontal-navy.svg   # Horizontal mark + navy wordmark (transparent)
│   ├── eggkeep-horizontal-white.svg  # Horizontal mark + white wordmark (transparent)
│   ├── eggkeep-wordmark-navy.svg  # Navy Eggkeep wordmark only (transparent)
│   ├── eggkeep-wordmark-white.svg # White Eggkeep wordmark only (transparent)
│   └── eggkeep-social-preview.svg # 1280x640 GitHub / OpenGraph social preview banner
├── png/                           # High-resolution PNG exports of the SVGs
│   ├── eggkeep-*.png              # Matching PNG for every SVG variant
│   └── icons/                     # App icons (16–512px tile & transparent desktop marks) + favicon.ico
└── tokens/
    ├── colors.json                # Machine-readable palette & typography JSON
    └── tokens.css                 # Ready-to-import CSS custom properties
```

The rules for using them are in the [brand guide](../BRAND_GUIDE.md). `scripts/brand-assets.py` makes every file here from `svg/eggkeep-logo.svg`.
