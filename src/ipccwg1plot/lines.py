"""Line widths and the historical-data line (see docs/style_spec.md, section 4)."""

from . import colors, sizes, text

HISTORICAL_WIDTH_MM = 0.5  # historical data: 0.5 mm black line (thicker than the guide's 0.35 mm)
MIN_COLOUR_WIDTH_MM = 0.2  # thinnest allowed colour line (guide p. 18)
MIN_BLACK_WIDTH_MM = 0.09  # thinnest allowed single black line (guide p. 18)


def plot_historical(ax, x, y, label=None):
    """Draw historical data as a 0.5 mm black line on top of the other lines.

    label: optional text written directly at the end of the line.
    Returns the line.
    """
    (line,) = ax.plot(
        x, y,
        color=colors.BLACK,  # black, written as #000000
        linewidth=sizes.mm_to_points(HISTORICAL_WIDTH_MM),  # 0.5 mm, converted to points
        zorder=3,  # draw above ordinary data lines (which use zorder 2)
    )
    if label:
        text.label_line(ax, line, label)  # direct label at the end of the line
    return line