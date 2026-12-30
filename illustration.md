---
type: note
subject: Eggkeep illustration and icon style
artifact: brand-guide
status: draft
owner: "@atterdag"
concepts: [branding, illustration]
tags: [branding, illustration]
sources: ["BRAND_GUIDE.md"]
date: 2026-12-30
---

# Illustration and icons

New artwork (spot illustrations, diagrams with characters, stickers, empty states) follows the logo's construction, so it looks like it belongs with the penguin.

## Style rules

1. **Flat vector.** Filled shapes only: no gradients, outlines, strokes, textures, drop shadows or blur.
2. **Split light.** Light comes from the viewer's left. Every rounded form is split by one vertical line through its centre: the left half in the lit tone, the right half in the shaded tone. Lit/shaded pairs:

   | Lit | Shaded |
   | :-- | :-- |
   | Penguin Slate Navy `#263a53` | Penguin Deep Navy `#1f2e45` |
   | White `#ffffff` | Cool Mist Gray `#e5e9ed` |
   | Sheltered Eggshell `#f2e6d0` | Eggshell Shadow `#e4d4b7` |
   | Penguin Orange `#f8982a` | the same (small parts are not split) |

3. **Palette only.** The nine logo colours ([BRAND_GUIDE.md](BRAND_GUIDE.md#3-color-palette)). Beak Coral only for openings and insides (the beak's mouth).
4. **Soft geometry.** Built from circles, ellipses and rounded rectangles; corners always rounded; no sharp points except the beak.
5. **Eyes.** A round navy pupil with a white catchlight in its upper right.
6. **Friendly, not cute.** One expression (calm, mildly cheerful). No tears, anger, winks or hearts. The penguin never appears injured, caged or defeated, including in error states.
7. **Background.** Penguin Tile Blue or white. Artwork on photos or gradients goes on a tile.

## The penguin as a character

- Proportions come from [eggkeep-mark.svg](logo/svg/eggkeep-mark.svg): head and body one continuous shape, belly an egg shape, feet two orange ovals, the egg standing on them.
- New poses keep the head, eyes, beak and belly unchanged; only wings and feet move.
- Props are allowed and drawn in the same style: a key, a fingerprint, a shield, a laptop. Use them to explain, not to promise: no padlock-plus-checkmark "secure" badges (see the rule against unfalsifiable superlatives in [linux-hello's AGENTS.md](https://github.com/Eggkeep/linux-hello/blob/main/AGENTS.md#documentation-docs)).
- The penguin has no official name yet. Do not call it Tux.

## Icons

- **Product UI icons** come from the desktop's icon theme (Breeze in Plasma), not from this style.
- **Marketing and documentation icons**: 24 × 24 grid, 2 px corner radius, filled, one colour (navy on light, white on blue or dark), split light only at 48 px and above.

## Diagrams

Architecture diagrams stay in Mermaid and Structurizr DSL with their default themes; see [applications.md](applications.md#diagrams) for when to apply brand colours.
