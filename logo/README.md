# Eggkeep Branding Kit

Complete vector (SVG), raster (PNG/ICO), design token, and brand guideline package for **Eggkeep** (*biometric- and PIN-gated passkeys and secrets for the Linux desktop*).

## Directory Structure

```text
eggkeep-branding/
├── BRAND_GUIDE.md                 # Full brand guidelines, usage rules, palette, typography, notices
├── README.md                      # This overview
├── svg/                           # 11 clean, scalable SVG vector master files
│   ├── eggkeep-mark.svg           # Primary waving penguin + egg mark (transparent)
│   ├── eggkeep-mark-no-egg.svg    # Original waving penguin mark without egg (transparent)
│   ├── eggkeep-tile.svg           # Square #248de0 app icon tile
│   ├── eggkeep-logo.svg           # 2048x2048 square #248de0 stacked badge
│   ├── eggkeep-stacked-navy.svg   # Stacked mark + navy wordmark (transparent)
│   ├── eggkeep-stacked-white.svg  # Stacked mark + white wordmark (transparent)
│   ├── eggkeep-horizontal-navy.svg   # Horizontal mark + navy wordmark (transparent)
│   ├── eggkeep-horizontal-white.svg  # Horizontal mark + white wordmark (transparent)
│   ├── eggkeep-wordmark-navy.svg  # Navy Eggkeep wordmark only (transparent)
│   ├── eggkeep-wordmark-white.svg # White Eggkeep wordmark only (transparent)
│   └── eggkeep-social-preview.svg # 1280x640 GitHub / OpenGraph social preview banner
├── png/                           # High-resolution PNG exports rendered directly from the SVGs
│   ├── eggkeep-*.png              # Matching PNG for every SVG variant
│   ├── icons/                     # App icons (16–512px tile & transparent desktop marks) + favicon.ico
│   └── generated-masters/         # 2048px reference master renders
└── tokens/
    ├── colors.json                # Machine-readable palette & typography JSON
    └── tokens.css                 # Ready-to-import CSS custom properties
```
