# Author checklist for IPCC AR7 WGI graphs

`ipccwg1plot` handles the design settings (sizes, fonts, colours, line widths, export). The rules below depend on **content**, so only you can apply them. Go through this list before submitting each figure.

Page numbers refer to the *AR7 IPCC Visual Style Guide for Authors*.

---

## 1. Before you start

- [ ] **Choose the size.** Use the presentation format (180 × 100 mm), the default in `make_figure`, unless the content truly needs a full page or a single column. Presentation-format figures are the easiest to share after the report is published. (p. 14)
- [ ] **Choose the simplest graph type** that shows the message. Prefer simple, classical graphs over complex ones, and follow standard conventions, e.g. time runs left to right. (p. 18)
- [ ] **Know your message.** Decide what a non-specialist should understand from the figure. This becomes your headline. (p. 15)

## 2. Headline, subhead and panel titles

- [ ] **The figure has a headline** written for non-expert audiences, summarising what the reader should understand from the figure as a whole. The figure intent is a good starting point. (p. 15)
- [ ] **The headline covers all panels.** If it doesn't make sense for every part of the figure, check whether every part is critical. (p. 15)
- [ ] **Technical detail goes in the subhead and panel titles**, not the headline. The subhead is optional. (p. 15)
- [ ] **Each panel title makes clear what the panel contains**, starting with a), b), c)… (added automatically by `add_panel_titles`). (p. 15)

## 3. Words in the figure

- [ ] **Acronyms and abbreviations are spelled out** in the headline, subhead, panel titles and labels, at least at their first use in the figure. This helps the figure stand alone in presentations. (pp. 15–16)
- [ ] **No jargon.** Use plain language throughout. (pp. 15–16)
- [ ] **Lines are labelled directly** at their ends where possible (`label_line`), instead of a separate legend. (p. 16)
- [ ] **Every visual cue is labelled**: colours, symbols, points, arrows, either directly (preferred) or in a legend. (p. 18)
- [ ] **Complex or unfamiliar parts are explained** with plain-language annotations (`annotate`), e.g. "this dip in temperature is due to the eruption of a volcano". (p. 16)
- [ ] **The figure can be understood without the caption.** Information critical to a non-expert's understanding is inside the figure itself. (p. 16)

## 4. Colour

- [ ] **Colour is used with intent.** Start with black, greys and one colour; use colour to highlight the key message. (p. 17)
- [ ] **Colours have consistent meaning**: scenario colours only for scenarios (`ip.colors.AR6`, `ip.colors.AR7`), warming-level colours only for warming levels (`ip.colors.GWL`). (p. 17)
- [ ] **Critical information is not coded with red vs green**, for readers with red/green colour blindness. (p. 17)
- [ ] **Colour is not the only way information is conveyed.** Labels are used where needed. (p. 17)
- [ ] **Context is greyed out and key content highlighted** in colour or black. (p. 18)

## 5. Keep it clear

- [ ] **Non-critical elements are reduced**, e.g. no extra background lines or decoration. (p. 18)
- [ ] **Everything stays within the figure dimensions**, including labels and annotations. (p. 18)

## 6. Before submitting

- [ ] **`save_figure` shows no warnings** apart from any you have agreed with the TSU (e.g. a missing Arial Narrow font). Each warning says how to fix the problem.
- [ ] **The caption is written separately** and kept outside the figure. It must be included in full whenever the figure is reproduced outside IPCC reports. (p. 14)
- [ ] **Both files are provided**: the SVG (vector) and the PNG, from `save_figure(fig, name, png=True)`. (p. 17)
- [ ] **Open the SVG** and check that the text is selectable and nothing is cut off.

---

## Already handled by the package

You do not need to check these if you used `make_figure`, the `ip.` text functions and `save_figure`:

- Figure sizes and the 225 mm maximum height (p. 14)
- Arial / Arial Narrow and all font sizes and weights (pp. 15, 18)
- Text, axis, gridline and background colours, and black written as `#000000` (pp. 17–18)
- Minimum line widths and the 0.35 mm black historical line (p. 18)
- SVG export with editable text, plus PNG (p. 17)