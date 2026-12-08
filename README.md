# ipccwg1plot

[![Tests](https://github.com/IPCC-AR7-WG1/ipccwg1plot/actions/workflows/tests.yml/badge.svg)](https://github.com/IPCC-AR7-WG1/ipccwg1plot/actions/workflows/tests.yml)

**Matplotlib styling for IPCC AR7 Working Group I graphs.**

`ipccwg1plot` applies the design rules of the *AR7 IPCC Visual Style Guide for Authors* (figure size, fonts, font sizes, colours, line widths, headlines, panel titles and export format) so chapter authors can focus on their science, not on design settings.

> **Status:** v0.2.0. Design reviewed by the IPCC AR7 WGI Technical Support Unit (TSU).
> Questions, problems and ideas are welcome: see [Reporting problems and ideas](#reporting-problems-and-ideas).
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
| Line widths | Colour lines ≥ 0.2 mm; historical data 0.5 mm black; single black lines ≥ 0.09 mm | Guide p. 18 |
| Colours | 12-colour data-visualisation palette (with gradual transitions), 2–4 variable palette, AR6 and AR7 scenario colours, Global Warming Levels, black and grey, no data / not assessed `#CAC7C7` | Guide p. 17; TSU decisions |
| Text colours | Headline, subhead, panel titles, tick labels, line and legend labels, annotations `#000000`; axes and axis labels `#6E6868` on white, `#635F60` on light grey (set automatically) | Guide p. 17–18 |
| Graph area | White (default) or light grey `#F2F2F3` | Guide p. 18; TSU decision |
| Alignment | Headline and subhead start on the first panel's y-axis line; y-axis labels centred between panel edge and tick labels | TSU decision |
| Gridlines | Very light horizontal lines, `#CAC7C7`, 0.2 mm | Guide p. 18 |
| Black | Always written as hex `#000000` | Guide p. 17 |
| Export | SVG by default; PNG also available | Guide p. 17 |

Captions are **not** drawn by the package. They stay outside the figure, as the guide shows.

### What you still need to do as an author

These rules depend on content, so no package can apply them for you (full list: [docs/author_checklist.md](docs/author_checklist.md)):

- Write a headline a non-specialist can understand.
- Spell out every acronym in headlines, subheads, panel titles and labels.
- Label lines directly where possible, rather than using a separate legend.
- Don't rely on red vs green, or on colour alone, to carry critical information.
- Keep graphs simple and follow standard conventions (for example, time runs left to right).

---

## Requirements

- Python 3.10 or newer
- **Arial** and **Arial Narrow** installed on your computer. macOS includes both; on Windows, Arial is built in and Arial Narrow comes with Microsoft Office. If either is missing, the package uses a substitute and shows a warning.
- [Git](https://git-scm.com/downloads) (for installing from GitHub; not needed when installing from the downloaded `.whl` file)
- [uv](https://docs.astral.sh/uv/) (recommended) or pip

## Installation

**With uv (recommended):**

```bash
# In a uv project (a folder with a pyproject.toml): adds ipccwg1plot as a dependency
uv add "git+https://github.com/IPCC-AR7-WG1/ipccwg1plot@v0.2.0"

# In any other environment: installs it without changing any project files
uv pip install "git+https://github.com/IPCC-AR7-WG1/ipccwg1plot@v0.2.0"
```

**With pip:**

```bash
pip install "git+https://github.com/IPCC-AR7-WG1/ipccwg1plot@v0.2.0"
```

**Without Git:** download `ipccwg1plot-0.2.0-py3-none-any.whl` from the
[Releases page](https://github.com/IPCC-AR7-WG1/ipccwg1plot/releases) and install it with
`pip install ipccwg1plot-0.2.0-py3-none-any.whl` (or `uv pip install ...`).

**Updating to a newer version:** run the same command with the new version number.
The [Releases page](https://github.com/IPCC-AR7-WG1/ipccwg1plot/releases) lists every version and what changed.

## Quick start

```python
import numpy as np
import ipccwg1plot as ip  # importing the package applies the IPCC style

years = np.arange(1850, 2025)
temperature = (years - 1850) ** 2 / 25000  # example data

fig, ax = ip.make_figure()  # 180 x 100 mm, the preferred presentation format
ip.add_headline(fig, "Global surface temperature has risen since 1850",
                subhead="Annual mean, relative to 1850–1900 (imaginary, placeholder data)"))
ip.plot_historical(ax, years, temperature, label="Observed")
ip.set_axis_labels(ax, y="Temperature change", y_detail="relative to 1850–1900 (°C)")

ip.save_figure(fig, "fig_example", png=True)  # fig_example.svg and fig_example.png
```

Main functions (full details: [docs/api.md](docs/api.md)):

| Function | What it does |
|---|---|
| `make_figure(size, panels, height_mm, background)` | Creates a correctly sized figure and its panels |
| `add_headline(fig, headline, subhead)` | Adds the headline and optional subhead |
| `add_panel_titles(axes, titles)` | Adds panel titles starting with a), b), c)… |
| `set_axis_labels(ax, x, y, x_detail, y_detail)` | Bold axis labels with optional detail lines |
| `label_line(ax, line, text)` | Labels a line directly at its end |
| `add_legend(ax, **kwargs)` | Adds a legend in Arial Narrow 7 pt (when direct labels are not possible) |
| `plot_historical(ax, x, y, label)` | Draws historical data as a 0.5 mm black line |
| `annotate(ax, text, xy, text_xy)` | Adds a plain-language annotation |
| `save_figure(fig, name, folder, png)` | Checks the figure against the guide, then saves SVG (and PNG) |
| `colors` | All IPCC colours, e.g. `ip.colors.AR6["SSP2-4.5"]` |

## Examples

Notebooks in the [examples](examples) folder, each with its finished figures shown:

| Notebook | What it shows |
|---|---|
| [01_quickstart.ipynb](examples/01_quickstart.ipynb) | The style guide's example figure (p. 18), step by step |
| [02_multi_panel.ipynb](examples/02_multi_panel.ipynb) | A four-panel figure with a), b), c), d) titles, and what happens when a title is missing |
| [03_scenarios.ipynb](examples/03_scenarios.ipynb) | AR6 (SSP) and AR7 scenario colours with direct line labels |
| [04_warming_levels.ipynb](examples/04_warming_levels.ipynb) | Global Warming Level line and fill colours |
| [05_colour_gallery.ipynb](examples/05_colour_gallery.ipynb) | Every colour in the package, with hex codes and names |

All example data is imaginary, placeholder data.

## Documentation

| Document | Contents |
|---|---|
| [docs/style_spec.md](docs/style_spec.md) | Every design rule, its exact value, its source and how the package handles it |
| [docs/api.md](docs/api.md) | Every function and its arguments |
| [docs/author_checklist.md](docs/author_checklist.md) | Rules authors must follow themselves |
| [CHANGELOG.md](CHANGELOG.md) | What changed in each version |

---

## Troubleshooting

**Warning: "'Arial Narrow' is not installed"**
Tick and line labels use Arial instead. Install Arial Narrow (included with Microsoft Office).
If it is already installed, matplotlib's font list may be out of date: run
`python -c "import matplotlib; print(matplotlib.get_cachedir())"`, delete the `fontlist-*.json`
file in that folder, and restart Python.

**Warnings when saving a figure**
`save_figure` checks the figure against the style guide and warns about problems such as a missing
headline, a changed figure size, an untitled panel or a line that is too thin. The figure is still saved;
each message says how to fix the problem.

**The figure in the notebook looks slightly different from the saved file**
The notebook preview is trimmed to its content. The saved SVG is the real figure, at exactly its preset size.

**Windows: "Can't find a usable init.tcl" when running a script**
This can happen with the Python that uv installs, when a script opens a plot window (`plt.show()`).
Notebooks are not affected. Set `TCL_LIBRARY` to the `tcl8.6` folder named in the error message, then run the script again:

```powershell
$env:TCL_LIBRARY = "C:\Users\<you>\AppData\Roaming\uv\python\<python version folder>\tcl\tcl8.6"
```

---

## Reporting problems and ideas

Please use **[GitHub Issues](https://github.com/IPCC-AR7-WG1/ipccwg1plot/issues)** for all questions,
problems and suggestions, rather than email. Every issue is recorded in one place, others with the same
problem can find the answer, and each fix is linked to the issue it solves.

1. **Search first:** check [existing issues](https://github.com/IPCC-AR7-WG1/ipccwg1plot/issues?q=is%3Aissue)
   (open and closed): your question may already be answered.
2. **Open a new issue:** click **New issue** and choose a form:
   - **Bug report**: something does not work as expected
   - **Design question or feature request**: a change to the figure design, or a new feature

## Contributing code

Code changes are welcome through **pull requests**. Changes cannot be pushed to the `main` branch directly: every change is reviewed by a maintainer and must pass the automated tests before it is merged.

1. **Open an issue first** describing the change, so it can be discussed before you write code.
2. **Fork** the repository on GitHub and create a branch for your change.
3. **Make the change**, following the existing style: line-by-line comments, values taken from [docs/style_spec.md](docs/style_spec.md), and a test for anything new.
4. **Run the checks** before pushing:

   ```bash
   uv run ruff check .
   uv run pytest -q
   ```

5. **Open a pull request** to `main`, linking the issue (e.g. "Fixes #12").
   GitHub Actions runs the tests automatically, and a maintainer reviews the change.

### What a good issue looks like

A good issue lets someone else see the problem on their own computer within a few minutes:

- **A clear title**, e.g. "Panel titles are cut off with three panels side by side",
  not "Problem with figure".
- **What happened, and what you expected** instead.
- **The shortest code that shows the problem**, using made-up data, so anyone can run it.
- **The full error message**, copied as text, not a screenshot of it.
- **A screenshot**, if the problem is about how a figure looks.
- **Your versions**: ipccwg1plot (`python -c "import ipccwg1plot; print(ipccwg1plot.__version__)"`),
  Python and operating system.
- **One problem per issue**, so each can be fixed and closed on its own.

**Example:**

> **Title:** Long panel titles are cut off with three panels side by side
>
> **What happened?** With `panels=(1, 3)`, a title longer than about 25 characters runs past the panel
> edge and is cut off in the saved SVG. I expected it to wrap onto two lines.
>
> **Code to reproduce the problem:**
> ```python
> import ipccwg1plot as ip
> fig, axes = ip.make_figure(panels=(1, 3))
> ip.add_headline(fig, "Example headline")
> ip.add_panel_titles(axes, ["A rather long panel title for testing", "Second", "Third"])
> ip.save_figure(fig, "test")
> ```
>
> **Error message or warnings:** none
>
> **ipccwg1plot version:** 0.2.0 · **Python and system:** Python 3.12, Windows 11

Issues are public: please use made-up data and do not include unpublished report material.

## Repository structure

```text
ipccwg1plot/
├── src/ipccwg1plot/   # the package code
├── tests/             # automated tests
├── examples/          # example notebooks
├── docs/              # style specification, API reference, author checklist
├── pyproject.toml     # package metadata and dependencies
├── uv.lock            # exact dependency versions
├── CHANGELOG.md       # version history
└── LICENSE            # Apache License 2.0
```

## For developers

```bash
git clone https://github.com/IPCC-AR7-WG1/ipccwg1plot   # get the code
cd ipccwg1plot
uv sync                                                  # create .venv with all dependencies
uv run pytest -q                                         # run the tests
uv run ruff check .                                      # check code style
```

In VS Code, select `.venv` as the Python interpreter and notebook kernel.
All values in the code come from [docs/style_spec.md](docs/style_spec.md): change a value there first, then in the code.

Before pushing, run `uv run ruff check .` and `uv run pytest -q`: GitHub Actions runs the same checks on every push.

**Visual check.** One GitHub Actions job (Linux, Python 3.12) compares the quick start figure with `tests/baseline/quickstart.png`. If a design change is intended and this check fails, download the `visual-results` artifact from the failed run, check the new image (and the `-failed-diff.png` image), and replace the reference image with it.

---

## Roadmap

- [x] **Phase 0:** repository setup (uv, package skeleton, README, license)
- [x] **Phase 1:** style specification (every guide rule mapped to code)
- [x] **Phase 2:** core modules (fonts, colours, sizes, style sheet, figure and text helpers, saving, checks)
- [x] **Phase 3:** example notebooks and full documentation
- [x] **Phase 4:** tests, continuous integration, TSU review
- [x] **Phase 5:** v0.1.0 pilot release (25 November 2026)
- [x] **Phase 6:** v0.2.0 with TSU review changes; public release


## Source

Design rules: *AR7 IPCC Visual Style Guide for Authors*, IPCC AR7 WGI Technical Support Unit.

## Authors

- **Aditya Narayan Rai**, AI Officer, IPCC AR7 Working Group I TSU
- **Mai Hong**, Data Scientist, IPCC AR7 Working Group I TSU
- **Arlene Birt**, Information design and Graphics officer, IPCC AR7 Working Group I TSU

Developed for the IPCC AR7 Working Group I Technical Support Unit (TSU).

**AI Use Declaration:** Claude, an AI model by Anthropic, was used to help write the code, tests and documentation. All of it was reviewed, tested and committed by the authors, who are responsible for the package.

## License

Released under the [Apache License 2.0](LICENSE).
