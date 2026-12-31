---
type: note
subject: Applying the Eggkeep brand to GitHub, documents, the desktop, diagrams and slides
artifact: brand-guide
status: draft
owner: "@atterdag"
concepts: [branding]
tags: [branding]
sources: ["BRAND_GUIDE.md"]
date: 2026-12-30
---

# Applications

## GitHub

| Place | File | Notes |
| :-- | :-- | :-- |
| Organisation avatar | [eggkeep-tile.png](logo/png/eggkeep-tile.png) | Upload limit 1 MB; GitHub crops to a rounded square |
| Repository social preview | [eggkeep-social-preview.png](logo/png/eggkeep-social-preview.png) | Repository settings, General, Social preview |
| README header | [eggkeep-logo.svg](logo/svg/eggkeep-logo.svg) at `width="240"`, centred | Used by [eggkeep's README](https://github.com/Eggkeep/eggkeep/blob/main/README.md) |

The README header uses the blue master because it reads the same in GitHub's light and dark modes. A transparent variant would lose either its navy body (dark mode) or its white text (light mode).

## Web pages and documents

- Load [tokens.css](logo/tokens/tokens.css); it defines the palette and the fonts.
- Page header: `eggkeep-horizontal-navy.svg` on a light page, `eggkeep-horizontal-white.svg` on a band in Penguin Tile Blue. In dark mode switch the header to a blue band rather than placing a transparent logo on a dark surface.
- Favicon: [eggkeep-tile.svg](logo/svg/eggkeep-tile.svg), with [eggkeep-tile-32.png](logo/png/icons/eggkeep-tile-32.png) as a fallback and [eggkeep-tile-180.png](logo/png/icons/eggkeep-tile-180.png) as the Apple touch icon.

```html
<link rel="icon" href="eggkeep-tile.svg" type="image/svg+xml">
<link rel="icon" href="eggkeep-tile-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="eggkeep-tile-180.png">
```

## Plasma and application icons

Eggkeep's own UI (prompts, greeter and lock-screen integration, enrolment, settings) follows the user's desktop, not the brand:

- **Colours and fonts** come from the active Plasma colour scheme and system font (Kirigami theme properties in QML). Do not hard-code brand colours or brand typefaces in the UI. Users choose their scheme for reasons such as high contrast or colour blindness, and an authentication prompt that ignores the system theme looks like a foreign window, which is the wrong signal on a prompt that asks for a PIN.
- **Status colours** (error, warning, success) come from the colour scheme, never from the brand palette.
- **The brand appears** in the About page, the first page of enrolment, the application icon, and the upper left corner of Eggkeep's own login screen.
- **The login screen** has colours of its own, because nobody has signed in yet whose scheme could be followed. It shows `eggkeep-tile.svg`, the one variant that may stand on any wallpaper, with the name and the line "Your secret never leaves the nest." beside it.
- **Application icon:** until a Breeze-style icon is drawn, use [eggkeep-tile.svg](logo/svg/eggkeep-tile.svg), installed to `hicolor/scalable/apps/` and named `eggkeep`. The transparent mark is not used as an icon because its navy body disappears on dark panels.

## Diagrams

- **In the eggkeep docs vault** (Mermaid and Structurizr): keep the default themes. GitHub and Obsidian switch them for dark mode; a forced brand theme would put navy text on a dark page.
- **Exported for slides or print**, use the brand theme:

```text
%%{init: {"theme": "base", "themeVariables": {
  "fontFamily": "Inter, sans-serif",
  "primaryColor": "#E5E9ED", "primaryTextColor": "#1F2E45", "primaryBorderColor": "#263A53",
  "secondaryColor": "#FFFFFF", "tertiaryColor": "#FFFFFF",
  "lineColor": "#263A53", "textColor": "#1F2E45",
  "clusterBkg": "#FFFFFF", "clusterBorder": "#248DE0"
}}}%%
```

Structurizr styles for the same purpose: elements `background #E5E9ED`, `color #1F2E45`, `stroke #263A53`; the software system in focus `background #248DE0`, `color #FFFFFF`.

## Slides

- **Title slide:** Penguin Tile Blue background, [eggkeep-stacked-white.svg](logo/svg/eggkeep-stacked-white.svg) or the logo, title in Plus Jakarta Sans 700 white.
- **Content slides:** white background, `eggkeep-horizontal-navy.svg` small in a bottom corner (at least 160 px wide), headings Plus Jakarta Sans 600 in Slate, body Inter 24 px or larger.
- **Section dividers:** Slate background, white Plus Jakarta Sans heading, no logo, or the tile.
- **Accent:** amber for one highlight per slide at most, on Slate only.

## Stickers, print and merchandise

- Use the tile or the master (the blue field holds the navy penguin on any surface).
- Print colours are not specified yet. Convert from the hex values and proof before a print run.

## Writing about the project

- **Eggkeep** in prose, one word with one capital. `eggkeep` only in identifiers, such as the names of programs and packages.
- Not "EK", "EggKeep" or "Egg Keep".
- "Your keys never leave the nest" is said only of passkeys kept in the TPM, the computer's security chip. A passkey that somebody chose to make copyable is kept in KeePassXC instead.
- "Your secret never leaves the nest" is said of the key that the PIN opens, which the TPM makes and never gives away. It is the line on the login screen, and may be used where Eggkeep is spoken of as a whole. Both end with a full stop, not with an exclamation mark.
- Describe what it does, plainly; no unfalsifiable superlatives ("bulletproof", "fully secure").
