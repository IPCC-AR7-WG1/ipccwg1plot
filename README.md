# ipccwg1plot

**Matplotlib styling for IPCC AR7 Working Group I graphs.**

`ipccwg1plot` applies the design rules of the *AR7 IPCC Visual Style Guide for Authors* (figure size, fonts, font sizes, colours, line widths, headlines, panel titles and export format) so chapter authors can focus on their science, not on design settings.

> **Status:** in development (v0.1.0). Not yet ready for chapter figures.
> A companion package for maps, `ipccwg1maps`, will follow.

---

## What the package handles for you

| Element | Rule from the style guide | Guide page |
|---|---|---|
| Figure size | Presentation 180 × 100 mm (preferred); full page 180 mm wide, max 225 mm high; single column 88 mm wide, 100 mm high (max 225 mm) | p. 14 |
| Fonts | Arial; Arial Narrow for labels and small text | p. 15 |
| Headline | Arial Bold, 14 pt; required on every figure | p. 15, 18 |
| Subhead | Arial, 10 pt; optional | p. 15, 18 |
| Panel title | Arial Bold, 10 pt, starting with a), b), c)… | p. 15, 18 |
| Axis labels | Arial Bold and Regular, 8 pt | p. 18 |
| Tick labels | Arial Narrow, 7 pt | p. 18 |
| Line widths | Colour lines ≥ 0.2 mm; historical data 0.35 mm black; single black lines ≥ 0.09 mm | p. 18 |
| Colours | AR6 and AR7 scenario colours, data-visualisation palettes, Global Warming Levels, greys, general IPCC colours | p. 17 |
| Black | Always written as hex `#000000` | p. 17 |
| Export | SVG by default; PNG also available | p. 17 |

Captions are **not** drawn by the package. They stay outside the figure.

### What you still need to do as an author

These rules depend on content, so no package can apply them for you:

- Write a headline which a non-specialist can understand.
- Spell out every acronym in headlines, subheads, panel titles and labels.
- Label lines directly where possible, rather than using a separate legend.
- Don't rely on red vs green, or on colour alone, to carry critical information.
- Keep graphs simple and follow standard conventions (for example, time runs left to right).

---

## Requirements

- Python 3.10 or newer
- **Arial** and **Arial Narrow** installed on your computer (standard on Windows and macOS)
- [uv](https://docs.astral.sh/uv/) (recommended) or pip

## Installation

The repository is currently private; you need access to it on GitHub.

**With uv (recommended):**

```bash
uv add git+https://github.com/IPCC-AR7-WG1/ipccwg1plot
```

**With pip:**

```bash
pip install git+https://github.com/IPCC-AR7-WG1/ipccwg1plot
```

## Quick start

*Coming in Phase 2: a short example showing a complete styled figure.*

---

## Repository structure

```text
ipccwg1plot/
├── src/ipccwg1plot/   # the package code
├── tests/             # automated tests
├── examples/          # example notebooks
├── docs/              # style specification and API notes
├── pyproject.toml     # package metadata and dependencies
└── uv.lock            # exact dependency versions
```

## For developers

```bash
git clone https://github.com/IPCC-AR7-WG1/ipccwg1plot.git   # get the code
cd ipccwg1plot
uv sync                                             # create .venv with all dependencies
uv run pytest -q                                    # run the tests
```

In VS Code, select `.venv` as the Python interpreter and notebook kernel.

---

## Roadmap

- [x] **Phase 0:** repository setup (uv, package skeleton, README)
- [ ] **Phase 1:** style specification (every guide rule mapped to code)
- [ ] **Phase 2:** core modules (fonts, colours, sizes, style sheet, figure and text helpers, saving, checks)
- [ ] **Phase 3:** example notebooks and full documentation
- [ ] **Phase 4:** tests, continuous integration, TSU review
- [ ] **Phase 5:** v0.1.0 release and author pilot


## Source

Design rules: *AR7 IPCC Visual Style Guide for Authors*, IPCC AR7 WGI Technical Support Unit.

## License

Released under the [Apache License 2.0](LICENSE).