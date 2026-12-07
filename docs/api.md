# ipccwg1plot API reference

Everything authors need, available after `import ipccwg1plot as ip`.
Importing the package applies the IPCC style to matplotlib automatically.

Units: figure sizes in **millimetres**, font sizes in **points**. All values come from [style_spec.md](style_spec.md).

**Contents**

1. [Typical workflow](#typical-workflow)
2. [Creating a figure](#creating-a-figure): `make_figure`
3. [Text](#text): `add_headline`, `add_panel_titles`, `set_axis_labels`, `label_line`, `add_legend`, `annotate`
4. [Lines](#lines): `plot_historical`
5. [Saving and checking](#saving-and-checking): `save_figure`, `check_figure`
6. [Colours](#colours): `ip.colors`
7. [Sizes](#sizes): `ip.sizes`
8. [Style](#style): `apply_style`

---

## Typical workflow

```python
import ipccwg1plot as ip

fig, axes = ip.make_figure(panels=(1, 2))          # figure and panels
ip.add_headline(fig, "Headline", subhead="...")     # headline (once per figure)
ip.add_panel_titles(axes, ["First", "Second"])      # panel titles a), b)
# plot your data with ordinary matplotlib calls (ax.plot, ax.bar, ...)
# plus ip.plot_historical, ip.label_line, ip.annotate
ip.set_axis_labels(axes[0], x="...", y="...")       # axis labels (once per panel)
ip.save_figure(fig, "fig_x_y", png=True)            # check and save
```

Any normal matplotlib command still works on the panels, e.g. `ax.set_xlim(...)`, `ax.fill_between(...)`.

---

## Creating a figure

### `make_figure(size="presentation", panels=(1, 1), height_mm=None, background=False)`

Creates a figure at a size from the style guide, with styled panels.

| Argument | Meaning | Default |
|---|---|---|
| `size` | `"presentation"` (180 × 100 mm), `"full_page"` (180 × 225 mm) or `"single_column"` (88 × 100 mm) | `"presentation"` |
| `panels` | `(rows, columns)` of panels, e.g. `(1, 2)` for two side by side | `(1, 1)` |
| `height_mm` | Custom height for `"full_page"` or `"single_column"`, up to 225 mm | preset height |
| `background` | `True` makes the graph area (inside the axes) light grey `#F2F2F3`; axis colours switch to `#635F60` automatically | `False` (white) |

**Returns** `(fig, axes)`:

- one panel → `axes` is that single panel
- several panels → `axes` is a list in reading order (left to right, then top to bottom): `axes[0]` is a), `axes[1]` is b), …

**Errors** (`ValueError`): unknown `size`; `height_mm` given for `"presentation"`; `height_mm` above 225 or not positive.

```python
fig, ax = ip.make_figure()                                      # one panel, 180 x 100 mm
fig, axes = ip.make_figure(size="full_page", height_mm=160, panels=(2, 2), background=True)
fig, axes = ip.make_figure(size="single_column", height_mm=150, panels=(2, 1))
```

**Done automatically:** figure size, panel spacing (nothing is cut off at the edges), y-axis labels centred between the panel edge and the tick labels, tick labels in Arial Narrow, axis grey matching the graph area.

---

## Text

### `add_headline(fig, headline, subhead=None)`

Adds the headline (Arial Bold 14 pt) and optional subhead (Arial 10 pt) above the panels. Both start exactly on the first panel's y-axis line, wrap onto several lines if needed, and the panels move down to make room. They are placed each time the figure is drawn, so axis labels can be added before or after the headline.

| Argument | Meaning |
|---|---|
| `fig` | The figure from `make_figure` |
| `headline` | Headline text, written for non-specialists |
| `subhead` | Optional technical detail or context |

**Returns** the headline text object.

**Call once per figure.** Calling it again adds a second headline on top of the first.

```python
ip.add_headline(fig, "Warming is fastest in the Arctic",
                subhead="Annual mean surface temperature change, 1950–2024")
```

### `add_panel_titles(axes, titles)`

Adds a title to each panel (Arial Bold 10 pt, left-aligned), with `a)`, `b)`, `c)` … added in front automatically.

| Argument | Meaning |
|---|---|
| `axes` | One panel or the list of panels from `make_figure` |
| `titles` | One title or a list of titles, in the same order as the panels (without the letter) |

**Errors** (`ValueError`): the number of titles differs from the number of panels.

Titles do not wrap: keep them short when panels sit side by side.

```python
ip.add_panel_titles(axes, ["Global average", "Land", "Ocean", "Arctic"])  # a) … d)
ip.add_panel_titles(ax, "Only panel")                                     # a) Only panel
```

### `set_axis_labels(ax, x=None, y=None, x_detail=None, y_detail=None)`

Sets axis labels: a bold main line plus an optional regular detail line, both 8 pt in the panel's axis grey.

| Argument | Meaning | Example |
|---|---|---|
| `x`, `y` | Main labels (bold) | `"Temperature change"` |
| `x_detail`, `y_detail` | Detail lines (regular) | `"relative to 1850–1900 (°C)"` |

Leave out any argument you do not need. **Call once per panel**: calling it again adds a second detail line.

```python
ip.set_axis_labels(ax, x="Year", y="Temperature change", y_detail="relative to 1850–1900 (°C)")
```

### `label_line(ax, line, text)`

Writes a label directly at the right-hand end of a line (Arial Narrow 7 pt, black). The style guide prefers this to a legend.

| Argument | Meaning |
|---|---|
| `ax` | The panel holding the line |
| `line` | The line returned by `ax.plot` (note the comma: `(line,) = ax.plot(...)`) |
| `text` | The label |

**Returns** the label object.

```python
(line,) = ax.plot(years, values, color=ip.colors.AR6["SSP2-4.5"])
ip.label_line(ax, line, "SSP2-4.5")
```

If a line continues into other lines (e.g. observations into projections), use `annotate` instead, so the label does not overlap them.

### `add_legend(ax, **kwargs)`

Adds a legend with labels in Arial Narrow 7 pt, black. **Use it only when lines cannot be labelled
directly** with `label_line`: the style guide prefers direct labels.

| Argument | Meaning |
|---|---|
| `ax` | The panel; lines need a `label=...` when plotted |
| `**kwargs` | Any other matplotlib legend option, e.g. `loc="upper left"`, `ncols=2` |

**Returns** the legend.

```python
ax.plot(years, values_a, label="Scenario A")
ax.plot(years, values_b, label="Scenario B")
ip.add_legend(ax, loc="upper left")
```

A plain `ax.legend()` still works, but uses Arial instead of Arial Narrow.

### `annotate(ax, text, xy, text_xy=None)`

Adds a plain-language annotation (Arial italic 8 pt, black).

| Argument | Meaning |
|---|---|
| `text` | The annotation; use `"\n"` for a new line |
| `xy` | Data coordinates `(x, y)` of the point the annotation is about |
| `text_xy` | Optional position of the text; if given, a thin 0.2 mm line joins the text to `xy` |

**Returns** the annotation object.

```python
ip.annotate(ax, "Observed", xy=(1972, 0.75))                                   # text at the point
ip.annotate(ax, "Volcanic eruption", xy=(1991, -0.3), text_xy=(1995, -0.5))   # text joined to the point
```

---

## Lines

### `plot_historical(ax, x, y, label=None)`

Draws historical data as a 0.5 mm black line (`#000000`), on top of all other lines.

| Argument | Meaning |
|---|---|
| `x`, `y` | The data |
| `label` | Optional label written at the end of the line |

**Returns** the line.

```python
ip.plot_historical(ax, years, observed, label="Observed")
```

Other lines use ordinary `ax.plot`. Without a `color`, they take the data palette colours in order; the default width (0.35 mm) meets the guide's minimum.

---

## Saving and checking

### `save_figure(fig, name, folder=".", png=False)`

Checks the figure against the style guide (see `check_figure`), then saves it.

| Argument | Meaning | Default |
|---|---|---|
| `name` | File name **without** extension, e.g. `"fig_2_11"` | required |
| `folder` | Where to save; created if missing | current folder |
| `png` | `True` also saves a PNG at 300 dpi | `False` (SVG only) |

**Returns** the list of saved file paths.

The SVG keeps its text editable and its exact preset size (no cropping). Problems found by the checks are shown as warnings; the figure is still saved.

```python
ip.save_figure(fig, "fig_2_11", folder="figures", png=True)  # figures/fig_2_11.svg and .png
```

### `check_figure(fig)`

Runs the style checks without saving. **Returns** the list of problems (empty if none) and shows each one as a warning.

| Check | Warning when |
|---|---|
| Headline | `add_headline` was not used |
| Size | the figure was not made with `make_figure`, was resized, or is taller than 225 mm |
| Panel titles | a figure with two or more panels has a panel without a title |
| Line widths | a colour line is thinner than 0.2 mm, or a black line thinner than 0.09 mm |
| Fonts | Arial or Arial Narrow was not found and a substitute was used |

---

## Colours

`ip.colors` holds every colour as a hex code (style spec section 3). Use these names instead of typing hex codes.

| Name | Type | Contents |
|---|---|---|
| `DATA` | list of 12 | Data palette in TSU order (lines get these automatically) |
| `DATA_2_TO_4` | list of 4 | Palette for 2–4 variables |
| `AR6` | dict | SSP scenarios by name: `AR6["SSP2-4.5"]` |
| `AR7` | dict | AR7 scenarios by code: `AR7["ML"]` |
| `AR7_NAMES` | dict | Full AR7 names by code: `AR7_NAMES["ML"]` → `"Medium-to-Low"` |
| `GWL` | dict | Warming levels by °C: `GWL[2]["fill"]`, `GWL[2]["line"]`; `GWL[0]` also has `"outline"` |
| `BLACK` | str | `#000000` |
| `AXIS_GREY_ON_WHITE` | str | `#6E6868` |
| `AXIS_GREY_ON_LIGHT_GREY` | str | `#635F60` |
| `WHITE` | str | `#FFFFFF` |
| `LIGHT_GREY_BACKGROUND` | str | `#F2F2F3` |
| `NO_DATA` | str | `#CAC7C7` (no data / not assessed) |
| `GRIDLINE` | str | `#CAC7C7` |

```python
ax.plot(x, y, color=ip.colors.AR7["L"])
ax.fill_between(x, low, high, color=ip.colors.GWL[1.5]["fill"])
```

See `examples/05_colour_gallery.ipynb` for every colour as a swatch.

---

## Sizes

`ip.sizes` holds the figure sizes (style spec section 1) and unit conversions.

| Name | Meaning |
|---|---|
| `FIGURE_SIZES_MM` | `{"presentation": (180, 100), "full_page": (180, 225), "single_column": (88, 100)}` |
| `MAX_HEIGHT_MM` | `225` |
| `figure_size(size, height_mm=None)` | `(width, height)` in inches for a preset (used by `make_figure`) |
| `mm_to_points(mm)` | Converts mm to points, e.g. for line widths: `linewidth=ip.sizes.mm_to_points(0.2)` |
| `mm_to_inches(mm)` | Converts mm to inches |

---

## Style

### `apply_style()`

Loads the IPCC style sheet and picks the fonts. **Runs automatically on import**; call it again only if another tool has changed matplotlib's settings (for example after `plt.style.use(...)`).

**Returns** the fonts in use: `{"main": "Arial", "narrow": "Arial Narrow"}` (or substitutes, with a warning).