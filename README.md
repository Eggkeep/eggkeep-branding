---
type: note
subject: Eggkeep brand, index and quick reference
artifact: brand-guide
status: active
owner: "@atterdag"
concepts: [branding, visual-identity]
tags: [branding, index]
sources: ["BRAND_GUIDE.md", "logo/svg/eggkeep-logo.svg", "scripts/brand-assets.py"]
date: 2026-12-30
---

# Eggkeep brand

<p align="center">
  <img src="logo/svg/eggkeep-logo.svg" alt="Eggkeep logo: a waving penguin with an egg on its feet" width="240">
</p>

This repository holds the logo, the colours and the brand rules of [Eggkeep](https://github.com/Eggkeep/linux-hello), a program that signs you in to a Linux desktop and to websites with a PIN, a finger or your face. The penguin guards its egg as the program guards your keys, in a security chip that they never leave.

| You want to | Read |
| :-- | :-- |
| Know the rules for the logo, colours, type and notices | [BRAND_GUIDE.md](BRAND_GUIDE.md) |
| Use the brand on GitHub, a web page, the desktop, a diagram or a slide | [applications.md](applications.md) |
| Draw something new in the same style | [illustration.md](illustration.md) |
| Find a logo file | [logo/README.md](logo/README.md) |
| Use the colours in code | [tokens.css](logo/tokens/tokens.css), [colors.json](logo/tokens/colors.json) |

## Which logo file

| You need | Use |
| :-- | :-- |
| An avatar, an app icon, a favicon, anything on a dark background | [eggkeep-tile](logo/svg/eggkeep-tile.svg) |
| The top of a README, a title slide | [eggkeep-logo](logo/svg/eggkeep-logo.svg) |
| A header on a light page | [eggkeep-horizontal-navy](logo/svg/eggkeep-horizontal-navy.svg) |
| A header on a blue band | [eggkeep-horizontal-white](logo/svg/eggkeep-horizontal-white.svg) |
| The penguin alone on a light background | [eggkeep-mark](logo/svg/eggkeep-mark.svg) |
| A picture for links to a repository | [eggkeep-social-preview.png](logo/png/eggkeep-social-preview.png) |

## Changing the logo

`logo/svg/eggkeep-logo.svg` is the master. A script makes every other drawing from it, so all of them stay the same shapes. No drawing may use a mask (`clip-path`), because Qt, which draws the icons on a KDE desktop, ignores masks.

```sh
scripts/brand-assets.py           # makes the SVG variants, the PNG files and the favicon (needs rsvg-convert: apt install librsvg2-bin)
scripts/brand-assets.py --check   # says whether a drawing is out of date; run it before every pull request
```

## Licence

LGPL-3.0-or-later, as for the rest of Eggkeep: see [COPYING.LESSER](COPYING.LESSER) and [COPYING](COPYING). Whether the logo and the name get a licence or rules of use of their own is not decided; that needs a decision record in [linux-hello-architecture](https://github.com/Eggkeep/linux-hello-architecture).

Eggkeep is an independent open-source project licensed under LGPL-3.0-or-later and is not affiliated with, endorsed by, or sponsored by Microsoft Corporation. Linux® is the registered trademark of Linus Torvalds in the U.S. and other countries.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).
