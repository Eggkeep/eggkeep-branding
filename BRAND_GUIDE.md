---
type: note
subject: Eggkeep brand guide, the logo, colours, type and notices
artifact: brand-guide
status: active
owner: "@atterdag"
concepts: [branding, visual-identity]
tags: [branding]
sources: ["logo/svg/eggkeep-logo.svg", "scripts/brand-assets.py", "logo/tokens/colors.json"]
date: 2026-12-30
---

# Eggkeep Brand Guide

**Tagline:** *Eggkeep: biometric- and PIN-gated passkeys and secrets for the Linux desktop*

## 1. Brand Identity & Voice

Eggkeep is an open-source Linux desktop authentication tool delivering PIN-rooted, biometric-unlocked passkeys and local sign-in backed by TPM 2.0, KDE Plasma integration, fingerprint and infrared face unlock, and optional KeePassXC portability.

* **Feel:** Protected, welcomed, completely at ease.
* **Visual World:** Sheltered Antarctic ice shelf — crisp snow, smooth slate pebbles, soft polar daylight, generous negative space, and flat 2D vector clarity.
* **Voice:** A quiet guardian who keeps things simple on the surface and airtight underneath. Write in plain, honest, concrete English. Explain how hardware protection works without security hype, and remain open about current limitations.

## 2. Logo System

The Eggkeep mark preserves the original waving penguin's exact silhouette, proportions, cheerful expression, and flat vertical center-split shading, adding a smooth warm eggshell-cream egg resting securely on the penguin's orange feet — symbolizing private keys kept safe inside the hardware TPM chip.

### Available Variants

| Asset | File (`svg/` & `png/`) | Recommended Use |
|---|---|---|
| Primary Mark | `eggkeep-mark` | Primary standalone icon on light surfaces; on dark ones use the tile |
| Mark (No Egg) | `eggkeep-mark-no-egg` | The penguin without the egg, for very small sizes in one colour |
| App Icon Tile | `eggkeep-tile` | Desktop launcher icons, avatars, favicons, KDE System Settings |
| Square Brand Badge | `eggkeep-logo` | Splash tiles, profile badges, square social avatars |
| Stacked Lockup (Navy) | `eggkeep-stacked-navy` | Centered hero headers and documentation on light backgrounds |
| Stacked Lockup (White) | `eggkeep-stacked-white` | Centered headers on dark or `#248de0` blue backgrounds |
| Horizontal Lockup (Navy) | `eggkeep-horizontal-navy` | Navigation bars, README headers, light documentation pages |
| Horizontal Lockup (White) | `eggkeep-horizontal-white` | Dark navigation bars, dark README themes, dark slides |
| Wordmark Only (Navy / White) | `eggkeep-wordmark-navy`, `eggkeep-wordmark-white` | Compact headers where the penguin mark appears separately |
| Social Preview Banner | `eggkeep-social-preview` | GitHub repository social preview (`1280x640`) and OpenGraph cards |

All files are made from one master, `logo/svg/eggkeep-logo.svg`, by `scripts/brand-assets.py`.

### Backgrounds

The penguin is navy. On a dark background a transparent mark loses its body and leaves floating eyes and a belly, so only these combinations are used.

| Background | Allowed variants |
|---|---|
| White, Crisp Snow, other light neutrals | `eggkeep-mark`, all `-navy` variants |
| Penguin Tile Blue `#248de0` | `eggkeep-logo`, `eggkeep-tile`, all `-white` variants |
| Slate, navy, any dark surface, dark mode | `eggkeep-tile`, `eggkeep-wordmark-white` |
| Photos, gradients, patterns | `eggkeep-tile` only |

### Minimum Sizes

| Variant | Minimum |
|---|---|
| Tile | 16 px |
| Mark | 24 px high |
| Stacked lockup | 120 px wide |
| Horizontal lockup | 160 px wide |

Below the size of a lockup, use the tile and set the name in text next to it.

### Logo Rules

**Do:**
* Keep the waving penguin's original proportions, colors, and vertical center-split shading completely intact.
* Maintain clearspace around the logo equal to at least the width of the penguin's beak on all sides.
* Place the logo as a clean flat 2D mark in a header lockup or corner with ample breathing room.
* Keep the wordmark as one joined word (`Eggkeep`) with the lighter Regular weight on `Egg` and Bold weight on `keep`.

**Don't:**
* Never redraw, distort, recolor, outline, or apply drop shadows or 3D gradients to the penguin mark.
* Never call the penguin Tux, which is the name of the Linux mascot, or combine it with another project's logo.
* Never use "Hello" phrasing or visual motifs reminiscent of Microsoft Windows Hello.
* Avoid dark "hacker terminal" clichés, neon glows, or generic padlock stock graphics.

## 3. Color Palette

### Logo Colors (Exact Vector Values)

| Token | Name | Hex | Usage |
|---|---|---|---|
| `--ek-penguin-navy-light` | Penguin Slate Navy | `#263a53` | Left half of penguin body |
| `--ek-penguin-navy-dark` | Penguin Deep Navy | `#1f2e45` | Right half of penguin body, eyes, navy wordmark |
| `--ek-penguin-belly-light` | Pure White | `#ffffff` | Left half of belly, white wordmark |
| `--ek-penguin-belly-shadow` | Cool Mist Gray | `#e5e9ed` | Right half of belly |
| `--ek-penguin-orange` | Penguin Orange | `#f8982a` | Beak and feet |
| `--ek-beak-coral` | Beak Coral | `#e46030` | Inner smiling beak detail |
| `--ek-egg-light` | Sheltered Eggshell | `#f2e6d0` | Primary egg fill |
| `--ek-egg-shadow` | Eggshell Shadow | `#e4d4b7` | Flat right-bottom egg shading |
| `--ek-tile-blue` | Penguin Tile Blue | `#248de0` | App icon tile, square badge, social preview background |

### Web & Documentation UI Palette

| Token | Name | Hex | Usage |
|---|---|---|---|
| `--ek-slate` | Deep Pebble Slate | `#1e293b` | Primary text and headings |
| `--ek-glacier` | Glacier Blue | `#3b82a6` | Secondary controls, icons, large headings, calm highlights |
| `--ek-glacier-deep` | Deep Glacier | `#2f6c8c` | Links and other small text on light surfaces |
| `--ek-glacier-light` | Light Glacier | `#8fc3da` | Links and other small text on Slate |
| `--ek-snow` | Crisp Snow | `#f6f9fc` | Page and documentation background |
| `--ek-eggshell` | Sheltered Eggshell | `#f2e6d0` | Subtle warm callout surfaces |
| `--ek-amber` | Warm Beak Amber | `#e09f3e` | Gentle attention and status accents |

### Contrast

The Web Content Accessibility Guidelines (WCAG) ask for a contrast of at least 4.5 for body text, and 3 for large text and icons.

| Text | Background | Contrast | Good for |
|---|---|---|---|
| Slate | Snow | 13.84 | Everything |
| Slate | Eggshell | 11.85 | Everything |
| Deep Glacier | Snow | 5.45 | Everything |
| Deep Glacier | Eggshell | 4.67 | Everything |
| Light Glacier | Slate | 7.65 | Everything |
| Glacier Blue | Snow | 4.03 | Large text and icons only |
| White | Penguin Tile Blue | 3.52 | Large text and the logo only |
| Amber | Slate | 6.41 | Everything |
| Amber | Snow | 2.16 | Never text; decoration only |

Inside the desktop, errors, warnings and success take their colours from the person's colour scheme and never from this palette.

## 4. Typography

* **Headings:** `Plus Jakarta Sans` (SemiBold 600 / Bold 700) — Google Fonts
* **Body:** `Inter` (Regular 400 / Medium 500 / SemiBold 600) — Google Fonts
* **Code & CLI:** `JetBrains Mono` (Regular 400 / Medium 500) — Google Fonts
* **Wordmark:** Outlined vector paths (`logo/svg/eggkeep-wordmark-*.svg`) preserving the rounded-terminal two-weight geometric style (`Egg` Regular + `keep` Bold).

Inside the desktop Eggkeep uses the system font. Do not commit font files here; all three are free under the SIL Open Font License.

## 5. Trademark & Attribution Notice

Include the following notice in the website footer and repository `README.md`:

> Eggkeep is an independent open-source project licensed under LGPL-3.0-or-later and is not affiliated with, endorsed by, or sponsored by Microsoft Corporation. Linux® is the registered trademark of Linus Torvalds in the U.S. and other countries.
