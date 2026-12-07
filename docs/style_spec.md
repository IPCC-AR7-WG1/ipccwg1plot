# ipccwg1plot style specification

This document lists every design rule that `ipccwg1plot` follows, the exact value used, where the rule comes from, and how the package handles it.

All values in the package code are taken from this document. If a value changes, update it here first.

**Sources**

- **Guide**: *AR7 IPCC Visual Style Guide for Authors*

**How each rule is handled**

| Code | Meaning |
|---|---|
| **E** (Enforced) | Applied automatically. The package's functions do not offer a way to change it. |
| **C** (Checked) | The package checks it when the figure is saved and shows a warning if it is broken. |
| **H** (Helper) | The package provides a function that makes it easy; the author decides when to use it. |
| **A** (Author) | Depends on content, so it cannot be automated. Listed in the author checklist. |

**Units:** 1 inch = 25.4 mm; 1 pt = 0.3528 mm. Matplotlib works in inches (sizes) and points (fonts, lines).

---

## 1. Figure size

| Preset name | Width | Height | Inches (w × h) | Source | Handling |
|---|---|---|---|---|---|
| `presentation` (default) | 180 mm | 100 mm | 7.087 × 3.937 | Guide p. 14 ("optimal format") | E |
| `full_page` | 180 mm | up to 225 mm | 7.087 × up to 8.858 | Guide p. 14 | E, C |
| `single_column` | 88 mm | 100 mm (up to 225 mm) | 3.465 × 3.937 (up to 8.858) | Guide p. 14 | E, C |

- The figure size includes the headline and subhead. Everything must stay inside these dimensions (Guide p. 18). **E**
- Heights above 225 mm are not allowed. **C**
- The caption is **not** part of the figure; space for it is left outside (Guide p. 14). **E**

## 2. Typography

Fonts are taken from the author's computer; the package does not bundle them.

| Element | Font | Weight | Size | Colour | Source | Handling |
|---|---|---|---|---|---|---|
| Headline | Arial | Bold | 14 pt | `#000000` | Guide p. 15, 18 | E, C (required) |
| Subhead (optional) | Arial | Regular | 10 pt | `#000000` | Guide p. 15, 18 | E |
| Panel title | Arial | Bold | 10 pt | `#000000` | Guide p. 15, 18 | E |
| Axis label, main line | Arial | Bold | 8 pt | axis grey (section 3.1) | Guide p. 18 | E |
| Axis label, detail line (optional) | Arial | Regular | 8 pt | axis grey (section 3.1) | Guide p. 18 | E |
| Tick labels | Arial Narrow | Regular | 7 pt | `#000000` | Guide p. 18 | E |
| Direct line labels | Arial Narrow | Regular | 7 pt | `#000000` | Package default | E |
| Legend labels | Arial Narrow | Regular | 7 pt | `#000000` | TSU (colour); Package default (font, size) | H (`add_legend`) |
| In-figure description (optional) | Arial | Regular | 8 pt | `#000000` | Guide p. 18; Package default | E |
| Annotations | Arial | Italic | 8 pt | `#000000` | TSU (colour, italic); Package default (size) | H |

- Sizes in the guide are **minimum** sizes (Guide p. 15). The package uses exactly these sizes.
- Panel titles start with a lowercase letter and a closing bracket: `a)`, `b)`, `c)`, then the title (Guide p. 15). **E**
- If Arial or Arial Narrow is missing, the package warns on import and falls back to matplotlib's default sans-serif font. **C**

## 3. Colours

All colours are written as hex codes. Black is always `#000000`, never `'black'` or RGB (Guide p. 17). **E**

### 3.1 Text, axes and backgrounds

| Use | White graph area | Light grey graph area | Source | Handling |
|---|---|---|---|---|
| Headline, subhead, panel titles, tick labels, line and legend labels, annotations | `#000000` | `#000000` | Guide p. 18 | E |
| Axis lines, tick marks, axis labels | `#6E6868` | `#635F60` | Guide p. 17 | E (switched automatically) |
| Graph area (inside the axes) | `#FFFFFF` | `#F2F2F3` | Guide p. 18; TSU | H (optional) |
| No data / not assessed | `#CAC7C7` | `#CAC7C7` | Guide p. 17 | H |

### 3.2 Data-visualisation palette (12 colours)

Replaces the "up to 10 variables" palette on Guide p. 17 (TSU).

`#112649`, `#275C7B`, `#5492CD`, `#96B8CA`, `#F5D0CC`, `#EAADA0`, `#DB7A52`, `#AE5E53`, `#9C3122`, `#E2C5A3`, `#CD9452`, `#965E29`

- Used automatically, in this order, when an author plots lines without choosing colours. **E**
- The order is this: its gradual transitions meet accessibility needs and avoid strong contrast between neighbouring colours, which would make one line look highlighted and create striping.

### 3.3 Palette for 2–4 variables

`#112649`, `#5492CD`, `#A3BDE3`, `#D5E4EF` (Guide p. 17; third colour corrected by the TSU). **H**

### 3.4 AR6 scenarios

| Scenario | Hex | Source |
|---|---|---|
| SSP5-8.5 | `#9A1D20` | TSU |
| SSP3-7.0 | `#DE2227` | TSU |
| SSP2-4.5 | `#F89623` | TSU |
| SSP1-2.6 | `#1A3865` | TSU |
| SSP1-1.9 | `#00AAD0` | TSU |

Handling: **H**, available by scenario name.

### 3.5 AR7 scenarios

| Scenario | Code | Hex | Source |
|---|---|---|---|
| High-to-Low | HL | `#53144D` | Guide p. 17 |
| High | H | `#A41212` | Guide p. 17 |
| Medium | M | `#FC7B03` | Guide p. 17 |
| Medium-to-Low | ML | `#DEC820` | Guide p. 17 |
| Low | L | `#6BB250` | Guide p. 17 |
| Low-to-Negative | LN | `#378896` | Guide p. 17 |
| Very Low | VL | `#404CA0` | Guide p. 17 |

Handling: **H**, available by scenario name and code.

### 3.6 Global Warming Levels (GWLs)

| Level | Fill | Line | Source |
|---|---|---|---|
| Pre-industrial / 0 °C | `#FFFFFF` with `#A7A5A5` outline | `#000000` | Guide p. 17 |
| 1.5 °C | `#EFCBC5` | `#C64F3A` | Guide p. 17 |
| 2 °C | `#EDBFC5` | `#B81F3D` | Guide p. 17 |
| 3 °C | `#D8BCCA` | `#78174A` | Guide p. 17 |
| 4 °C | `#C6B8C8` | `#5B164C` | Guide p. 17 |
| 5 °C | `#B29DB6` | `#2A0F2D` | Guide p. 17 |

Handling: **H**, available by warming level.

### 3.7 Colours not used for graphs

The "General IPCC colours" on Guide p. 17 (IPCC Blue, Warm Blue, Dark Blue, Warm Red, Bright Red, Dark Orange, Warm Mustard, Warm Yellow, Warm Green, Bright Green and their tints) are brand colours for graphic design. They are **not** included in the package.

## 4. Lines, axes and gridlines

| Element | Value | Source | Handling |
|---|---|---|---|
| Colour data lines | at least 0.2 mm (0.57 pt) | Guide p. 18 (0.35 mm); TSU: 0.5 mm | C |
| Historical data line | 0.5 mm (1.42 pt), `#000000` | Guide p. 18 | H |
| Single black lines | at least 0.09 mm (0.26 pt) | Guide p. 18 | C |
| Default data line width | 0.35 mm (1.0 pt) | Package default | E |
| Gridlines | horizontal only, `#CAC7C7`, 0.2 mm (0.57 pt) | Guide p. 18 | E |
| Axis lines (spines) | left and bottom only | Guide p. 18; Package default | E |
| Axis line and tick mark width | 0.2 mm (0.57 pt) | Package default | E |
| Tick marks | outward | Guide p. 18 (mock-up); Package default | E |

- Keep background guide lines to a minimum (Guide p. 18). Gridlines are light for this reason. **E**
- Show context information in grey and key content in colour or black (Guide p. 18). **A** (left to authors)

## 5. Layout

| Rule | Source | Handling |
|---|---|---|
| Every figure has a headline | Guide p. 15 | C |
| Headline and subhead sit above all panels and start exactly on the first panel's y-axis line | Guide p. 15, 18; TSU | E |
| The graph area (inside the axes) can be white (default) or light grey; there is no grey box around panels | TSU | H |
| Each y-axis label is centred between the panel's edge and its tick labels | TSU | E |
| Multi-panel figures: one headline for the whole figure, plus a title for each panel | Guide p. 15 | E, C |
| Captions are kept outside the figure and not drawn by the package | Guide p. 14 | E |

## 6. Labelling

| Rule | Source | Handling |
|---|---|---|
| Label lines directly at their end where possible, instead of a legend | Guide p. 16, 18 | H, A |
| All visual cues (colours, symbols, points, arrows) are labelled directly or in a legend | Guide p. 18 | A |
| Use annotations to explain complex parts in plain language | Guide p. 16 | H, A |
| Annotations ideally use a handwritten-style font (e.g. Uberhand Pro); the package uses Arial italic, the closest Arial style, because Uberhand Pro is a commercial font | Guide p. 16; TSU | E |

## 7. Export

| Rule | Source | Handling |
|---|---|---|
| Default format: SVG | TSU | E |
| PNG also available | Guide p. 17; TSU | H |
| PNG resolution: 300 dpi | Proposed | E |
| Text in the SVG stays as editable text (not converted to shapes) | Proposed | E |
| Figure saved at exactly its preset size (no automatic cropping) | Proposed | E |

## 8. Checks run when saving

`save_figure` warns (it does not stop the save) when:

1. The figure has no headline.
2. The figure is taller than 225 mm or wider than its preset.
3. A multi-panel figure has a panel without a title.
4. A colour line is thinner than 0.2 mm, or a black line is thinner than 0.09 mm.
5. Arial or Arial Narrow was not found and a fallback font was used.

## 9. Author responsibilities

These depend on content and cannot be automated (Guide pp. 15–18):

- Write the headline for non-specialists: what should the reader understand from the figure?
- Spell out every acronym in headlines, subheads, panel titles and labels.
- Avoid jargon; keep critical information inside the figure, not only in the caption.
- Do not rely on red vs green, or on colour alone, to carry critical information.
- Prefer simple, classical graph types and standard conventions (e.g. time runs left to right).
- Grey out context information; highlight the key content.

## 10. Proposed defaults

| # | Item | Proposed value |
|---|---|---|
| 1 | Font and size of line labels and legend labels | Arial Narrow, 7 pt |
| 2 | Size of in-figure description and annotations | Arial, 8 pt |
| 3 | Annotation font (Uberhand Pro is commercial) | Arial italic (changed 7 December 2026) |
| 4 | Default data line width | 0.35 mm (1.0 pt) |
| 5 | Axis line and tick mark width | 0.2 mm (0.57 pt) |
| 6 | Axis lines | left and bottom only; outward ticks |
| 7 | PNG resolution | 300 dpi |
| 8 | SVG text | kept as editable text |
| 9 | Save size | exact preset size, no automatic cropping |

## Change log

- **2026-11-18**: first version, based on Guide pp. 14–18.
- **2026-12-07**: annotations changed to Arial italic (TSU review).
- **2026-12-07**: historical data line 0.5 mm, to stand apart from the AR7 High-to-Low scenario (TSU review).
- **2026-12-07**: single data palette order (TSU order); contrast-ordered version removed (TSU review).
- **2026-12-07**: third colour of the 2–4 variable palette corrected to `#A3BDE3` (TSU review).
- **2026-12-07**: graph area white or light grey, no grey box around panels; y-axis labels centred between panel edge and tick labels; headline and subhead aligned with the first y-axis (TSU review).
- **2026-12-07**: `add_legend` helper for legends in Arial Narrow 7 pt (matplotlib cannot apply this automatically).