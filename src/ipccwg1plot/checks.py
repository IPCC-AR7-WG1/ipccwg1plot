"""Checks run when a figure is saved (see docs/style_spec.md, section 8)."""

import warnings

from matplotlib.colors import to_hex

from . import colors, fonts, lines, sizes, style


def check_figure(fig):
    """Check a figure against the style guide and warn about every problem found.

    Returns the list of problems (empty if everything is fine).
    """
    problems = []  # collect every problem found
    problems += _check_headline(fig)
    problems += _check_size(fig)
    problems += _check_panel_titles(fig)
    problems += _check_line_widths(fig)
    problems += _check_fonts()
    for problem in problems:
        warnings.warn(problem, stacklevel=3)  # point the warning at the author's save_figure() call
    return problems


def _check_headline(fig):
    """Every figure needs a headline (guide p. 15)."""
    if not getattr(fig, "ipcc_headline", None):  # set by add_headline(); missing otherwise
        return ["The figure has no headline. Add one with add_headline()."]
    return []


def _check_size(fig):
    """The figure must keep its preset size and be no taller than 225 mm (guide p. 14)."""
    preset = getattr(fig, "ipcc_size_mm", None)  # set by make_figure(); missing otherwise
    if preset is None:
        return ["The figure was not created with make_figure(), so its size may not follow the guide."]
    width_in, height_in = fig.get_size_inches()  # the size the figure has now
    actual = (width_in * sizes.MM_PER_INCH, height_in * sizes.MM_PER_INCH)  # in mm
    problems = []
    if round(actual[0]) != round(preset[0]) or round(actual[1]) != round(preset[1]):
        problems.append(
            f"The figure size was changed to {actual[0]:.0f} x {actual[1]:.0f} mm; "
            f"it should be {preset[0]:.0f} x {preset[1]:.0f} mm."
        )
    if actual[1] > sizes.MAX_HEIGHT_MM + 0.5:  # allow for rounding
        problems.append(f"The figure is {actual[1]:.0f} mm high; the maximum is {sizes.MAX_HEIGHT_MM} mm.")
    return problems


def _check_panel_titles(fig):
    """In multi-panel figures every panel needs a title (guide p. 15)."""
    panels = fig.axes  # every panel in the figure
    if len(panels) < 2:  # a single panel does not need its own title
        return []
    untitled = sum(1 for ax in panels if not ax.get_title(loc="left"))  # panels without a title
    if untitled:
        return [f"{untitled} of {len(panels)} panels have no title. Add them with add_panel_titles()."]
    return []


def _check_line_widths(fig):
    """Colour lines must be at least 0.2 mm, black lines at least 0.09 mm (guide p. 18)."""
    problems = []
    for ax in fig.axes:
        for line in ax.get_lines():  # data lines only (gridlines and axis lines are not included)
            width_mm = line.get_linewidth() / sizes.POINTS_PER_INCH * sizes.MM_PER_INCH  # points -> mm
            is_black = to_hex(line.get_color()).upper() == colors.BLACK
            minimum = lines.MIN_BLACK_WIDTH_MM if is_black else lines.MIN_COLOUR_WIDTH_MM
            if width_mm < minimum:
                kind = "black" if is_black else "colour"
                problems.append(f"A {kind} line is {width_mm:.2f} mm wide; the minimum is {minimum} mm.")
    return problems


def _check_fonts():
    """Arial and Arial Narrow should be in use (guide p. 15)."""
    active = style.active_fonts or {}  # fonts chosen by apply_style()
    if active.get("main") != fonts.FONT or active.get("narrow") != fonts.NARROW_FONT:
        message = (
            f"Substitute fonts were used ({active.get('main')}, {active.get('narrow')}); "
            f"install {fonts.FONT} and {fonts.NARROW_FONT} to match the style guide."
        )
        return [message]
    return []