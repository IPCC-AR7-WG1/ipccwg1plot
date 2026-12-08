# Changelog

All notable changes to `ipccwg1plot` are recorded here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and version numbers follow [Semantic Versioning](https://semver.org/): MAJOR.MINOR.PATCH, where MAJOR changes can break existing figure code, MINOR adds features, and PATCH fixes bugs.

## [Unreleased]

## [0.2.0] - 2026-12-08

Changes from the TSU design review. First public release.

### Added

- `add_legend(ax, **kwargs)`: a legend with labels in Arial Narrow 7 pt, for when lines cannot be labelled directly.
- GitHub issue forms for bug reports and design or feature requests; README section on reporting problems.

### Changed

- Annotations now use Arial italic, the closest Arial style to the preferred handwritten font.
- Historical data line is now 0.5 mm (was 0.35 mm), to stand apart from scenario lines of similar tone.
- The data palette `ip.colors.DATA` now uses the TSU order, whose gradual transitions avoid striping.
- `make_figure(background=True)` now makes only the graph area light grey; the grey box around whole panels is removed.
- Y-axis labels are centred between the panel's edge and its tick labels.
- The headline and subhead now start exactly on the first panel's y-axis line.
- Example figures now say "imaginary, placeholder data"; the warming-levels example no longer uses reference lines.

### Removed

- `ip.colors.DATA_ORIGINAL_ORDER`: use `ip.colors.DATA`, which now has the same order.

### Fixed

- Third colour of the 2–4 variable palette corrected to `#A3BDE3` (was `#4E8FCC`, an error in the style guide).

### Known issues

- Long panel titles do not wrap and can be cut off when panels sit side by side; keep titles short.
- On Windows, scripts that open plot windows with the Python installed by uv may fail with an
  `init.tcl` error; see Troubleshooting in the README. Notebooks are not affected.

## [0.1.0] - 2026-11-25

First pilot release. Design review by the TSU is in progress; figures may change in a later version.

### Added

- **Figures:** `make_figure` with the three style-guide sizes (presentation 180 × 100 mm, full page 180 × up to 225 mm, single column 88 × up to 225 mm), panels in reading order, and the optional light grey panel background `#F2F2F3` with matching axis grey.
- **Text:** `add_headline` (with automatic wrapping and space for the headline and subhead), `add_panel_titles` (automatic a), b), c)), `set_axis_labels` (bold main line plus regular detail line), `label_line` (direct line labels) and `annotate` (plain-language annotations).
- **Lines:** `plot_historical` for the 0.35 mm black historical-data line.
- **Colours:** 12-colour data palette (default contrast order and original order), 2–4 variable palette, AR6 and AR7 scenario colours, Global Warming Level fill and line colours, text, axis, background and no-data colours.
- **Style sheet:** fonts, font sizes, colours, line widths, light horizontal gridlines, left and bottom axis lines, outward ticks, and SVG/PNG save settings, applied on import.
- **Fonts:** uses Arial and Arial Narrow from the author's computer, with a warning and a substitute font if either is missing.
- **Saving:** `save_figure` saves SVG by default (editable text, exact figure size) and PNG at 300 dpi on request.
- **Checks:** `check_figure`, run by `save_figure`, warns about a missing headline, changed or oversized figure, untitled panels, lines below the minimum width, and substitute fonts.
- **Examples:** five notebooks: quick start (style guide p. 18 mock-up), multi-panel figure, scenario colours, Global Warming Levels, colour gallery.
- **Documentation:** README, style specification, API reference and author checklist.
- **Testing:** automated tests on Windows, macOS and Linux for Python 3.10–3.15 on every push, plus a visual check of the quick start figure against a stored reference image.

### Known issues

- Long panel titles do not wrap and can be cut off when panels sit side by side; keep titles short.
- On Windows, scripts that open plot windows with the Python installed by uv may fail with an `init.tcl` error; see Troubleshooting in the README. Notebooks are not affected.