# ipccwg1plot

**Matplotlib styling for IPCC AR7 Working Group I graphs.**

`ipccwg1plot` applies the design rules of the *AR7 IPCC Visual Style Guide for Authors* (figure size, fonts, font sizes, colours, line widths, headlines, panel titles and export format) so chapter authors can focus on their science, not on design settings.

> **Status:** in development (v0.1.0). Not yet ready for chapter figures.
> A companion package for maps, `ipccwg1maps`, will follow.

---

## What the package handles for you

| Element | Rule | Source |
|---|---|---|
| Figure size | Presentation 180 × 100 mm (preferred); full page 180 mm wide, max 225 mm high; single column 88 mm wide, 100 mm high (max 225 mm) | Guide p. 14 |
| Fonts | Arial; Arial Narrow for labels and small text (uses the copies installed on your computer) | Guide p. 15 |
| Headline | Arial Bold, 14 pt, `#000000`; required on every figure | Guide p. 15, 18 |
| Subhead | Arial, 10 pt, `#000000`; optional | Guide p. 15, 18 |
| Panel title | Arial Bold, 10 pt, `#000000`, starting with a), b), c)… | Guide p. 15, 18 |
| Axis labels | Arial Bold and Regular, 8 pt | Guide p. 18 |
| Tick labels | Arial Narrow, 7 pt, `#000000` | Guide p. 18 |
| Line widths | Colour lines ≥ 0.2 mm; historical data 0.35 mm black; single black lines ≥ 0.09 mm | Guide p. 18 |
| Colours | 12-colour data-visualisation palette (ordered for contrast between neighbouring lines), 2–4 variable palette, AR6 and AR7 scenario colours, Global Warming Levels, black and grey, no data / not assessed `#CAC7C7` | Guide p. 17 |
| Text colours | Headline, subhead, panel titles, tick labels, line and legend labels, annotations `#000000`; axes and axis labels `#6E6868` on white, `#635F60` on light grey (set automatically) | Guide p. 17–18 |
| Panel background | Optional light grey box `#F2F2F3` | Guide p. 18 |
| Gridlines | Very light horizontal lines, `#CAC7C7`, 0.2 mm | Guide p. 18 |
| Black | Always written as hex `#000000` | Guide p. 17 |
| Export | SVG by default; PNG also available | Guide p. 17 |

Captions are **not** drawn by the package. They stay outside the figure, as the guide shows.

### What you still need to do as an author

These rules depend on content, so no package can apply them for you:

- Write a headline a non-specialist can understand.
- Spell out every acronym in headlines, subheads, panel titles and labels.
- Label lines directly where possible, rather than using a separate legend.
- Don't rely on red vs green, or on colour alone, to carry critical information.
- Keep graphs simple and follow standard conventions (for example, time runs left to right).

---

## Requirements

- Python 3.10 or newer
- - **Arial** and **Arial Narrow** installed on your computer. macOS includes both; on Windows, Arial is built in and Arial Narrow comes with Microsoft Office. If either is missing, the package uses a substitute and shows a warning.
- [Git](https://git-scm.com/downloads)
- [uv](https://docs.astral.sh/uv/) (recommended) or pip

## Installation

The repository is currently private; you need access to it on GitHub.
The first install will ask you to sign in to GitHub.

**With uv (recommended):**

```bash
# In a uv project (a folder with a pyproject.toml): adds ipccwg1plot as a dependency
uv add git+https://github.com/IPCC-AR7-WG1/ipccwg1plot

# In any other environment: installs it without changing any project files
uv pip install git+https://github.com/IPCC-AR7-WG1/ipccwg1plot
```

**With pip:**

```bash
pip install git+https://github.com/IPCC-AR7-WG1/ipccwg1plot
```

## Quick start

```python
import numpy as np
import ipccwg1plot as ip  # importing the package applies the IPCC style

years = np.arange(1850, 2025)
temperature = (years - 1850) ** 2 / 25000  # example data

fig, ax = ip.make_figure()  # 180 x 100 mm, the preferred presentation format
ip.add_headline(fig, "Global surface temperature has risen since 1850",
                subhead="Annual mean, relative to 1850–1900")
ip.plot_historical(ax, years, temperature, label="Observed")
ip.set_axis_labels(ax, y="Temperature change", y_detail="relative to 1850–1900 (°C)")

ip.save_figure(fig, "fig_example", png=True)  # fig_example.svg and fig_example.png
```

Main functions:

| Function | What it does |
|---|---|
| `make_figure(size, panels, height_mm, background)` | Creates a correctly sized figure and its panels |
| `add_headline(fig, headline, subhead)` | Adds the headline and optional subhead |
| `add_panel_titles(axes, titles)` | Adds panel titles starting with a), b), c)… |
| `set_axis_labels(ax, x, y, x_detail, y_detail)` | Bold axis labels with optional detail lines |
| `label_line(ax, line, text)` | Labels a line directly at its end |
| `plot_historical(ax, x, y, label)` | Draws historical data as a 0.35 mm black line |
| `annotate(ax, text, xy, text_xy)` | Adds a plain-language annotation |
| `save_figure(fig, name, folder, png)` | Checks the figure against the guide, then saves SVG (and PNG) |
| `colors` | All IPCC colours, e.g. `ip.colors.AR6["SSP2-4.5"]` |

---

## Repository structure

```text
ipccwg1plot/
├── src/ipccwg1plot/   # the package code
├── tests/             # automated tests
├── examples/          # example notebooks
├── docs/              # style specification and API notes
├── pyproject.toml     # package metadata and dependencies
├── uv.lock            # exact dependency versions
└── LICENSE            # Apache License 2.0
```

## For developers

```bash
git clone https://github.com/IPCC-AR7-WG1/ipccwg1plot   # get the code
cd ipccwg1plot
uv sync                                                  # create .venv with all dependencies
uv run pytest -q                                         # run the tests
```

In VS Code, select `.venv` as the Python interpreter and notebook kernel.

---

## Roadmap

- [x] **Phase 0:** repository setup (uv, package skeleton, README, license)
- [x] **Phase 1:** style specification (every guide rule mapped to code)
- [x] **Phase 2:** core modules (fonts, colours, sizes, style sheet, figure and text helpers, saving, checks)
- [ ] **Phase 3:** example notebooks and full documentation
- [ ] **Phase 4:** tests, continuous integration, TSU review
- [ ] **Phase 5:** v0.1.0 release and author pilot


## Source

Design rules: *AR7 IPCC Visual Style Guide for Authors*, IPCC AR7 WGI Technical Support Unit.

## License

Released under the [Apache License 2.0](LICENSE).
