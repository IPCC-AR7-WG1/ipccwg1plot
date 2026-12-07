"""Headlines, panel titles, axis labels, line labels and annotations (see docs/style_spec.md, sections 2 and 6)."""

import string

from . import colors, figure, style

MARGIN_MM = 2  # gap between the figure edge and the headline, and below the subhead
HEADLINE_SIZE = 14  # headline: Arial Bold 14 pt
SUBHEAD_SIZE = 10  # subhead: Arial 10 pt
LABEL_SIZE = 7  # line labels: Arial Narrow 7 pt
ANNOTATION_SIZE = 8  # annotations: Arial italic 8 pt (closest to the preferred handwritten style)
DETAIL_SIZE = 8  # axis label detail line: Arial 8 pt, regular
LINE_LABEL_GAP_PT = 3  # gap between the end of a line and its label, in points


def _mm_to_pixels(fig, mm):
    """Convert a distance in mm to pixels on this figure."""
    return mm / 25.4 * fig.dpi  # mm -> inches -> pixels


def _wrap(fig, text_object, max_width_px):
    """Insert line breaks into a text so that no line is wider than max_width_px."""
    renderer = fig.canvas.get_renderer()  # the tool that measures text on screen
    words = text_object.get_text().split()  # the text, word by word
    lines = [words[0]]  # start the first line with the first word
    for word in words[1:]:
        text_object.set_text(lines[-1] + " " + word)  # try adding the next word to the current line
        if text_object.get_window_extent(renderer).width > max_width_px:
            lines.append(word)  # too wide: start a new line with this word
        else:
            lines[-1] += " " + word  # fits: keep the word on the current line
    text_object.set_text("\n".join(lines))  # put the wrapped text back


def add_headline(fig, headline, subhead=None):
    """Add the headline (and optional subhead) at the top left and keep space for them.

    Long headlines are wrapped onto several lines to fit the figure width.
    """
    fig_width_px = fig.bbox.width  # figure width in pixels
    fig_height_px = fig.bbox.height  # figure height in pixels
    margin_px = _mm_to_pixels(fig, MARGIN_MM)  # outer margin in pixels
    max_width_px = fig_width_px - 2 * margin_px  # text may use the full width minus the margins

    # Headline: top-left corner, bold, black
    x = margin_px / fig_width_px  # left edge, as a fraction of the figure width
    top = 1 - margin_px / fig_height_px  # top edge, as a fraction of the figure height
    head = fig.text(
        x, top, headline,
        fontsize=HEADLINE_SIZE, fontweight="bold", color=colors.BLACK,
        ha="left", va="top",  # anchor the text by its top-left corner
    )
    head.set_in_layout(False)  # the layout must not move the panels around this text
    _wrap(fig, head, max_width_px)  # break long headlines onto several lines
    bottom_px = head.get_window_extent(fig.canvas.get_renderer()).y0  # lowest point of the headline

    # Subhead (optional): directly below the headline, regular weight, black
    if subhead:
        sub_top = (bottom_px - _mm_to_pixels(fig, 1)) / fig_height_px  # 1 mm below the headline
        sub = fig.text(
            x, sub_top, subhead,
            fontsize=SUBHEAD_SIZE, color=colors.BLACK, ha="left", va="top",
        )
        sub.set_in_layout(False)
        _wrap(fig, sub, max_width_px)
        bottom_px = sub.get_window_extent(fig.canvas.get_renderer()).y0  # new lowest point

    # Keep the space from the top of the figure down to the text, plus a margin, free of panels
    header_mm = (fig_height_px - bottom_px) / fig.dpi * 25.4 + MARGIN_MM
    figure.set_header_height(fig, header_mm)

    fig.ipcc_headline = headline  # remember the headline for the save checks
    return head


def add_panel_titles(axes, titles):
    """Give each panel its title, starting with a), b), c) ... in reading order.

    axes: one panel or a list of panels (as returned by make_figure).
    titles: one title or a list of titles, in the same order as the panels.
    """
    if not isinstance(axes, (list, tuple)):  # a single panel: wrap it in a list
        axes, titles = [axes], [titles]
    if len(axes) != len(titles):  # every panel needs exactly one title
        raise ValueError(f"Got {len(titles)} titles for {len(axes)} panels.")
    for letter, ax, title in zip(string.ascii_lowercase, axes, titles):
        ax.set_title(f"{letter}) {title}")  # bold, 10 pt, black, left-aligned (from the style sheet)


def set_axis_labels(ax, x=None, y=None, x_detail=None, y_detail=None):
    """Set axis labels: a bold main line, plus an optional regular detail line.

    x, y: main labels (bold), e.g. "Temperature change".
    x_detail, y_detail: optional details (regular), e.g. "relative to 1850-1900 (°C)".
    """
    grey = ax.xaxis.label.get_color()  # the axis grey already chosen for this panel
    if x:
        ax.set_xlabel(x)  # bold main label from the style sheet
    if y:
        ax.set_ylabel(y)
    if x_detail:
        # Detail line just below the horizontal axis label, centred under it
        ax.annotate(
            x_detail, xy=(0.5, 0), xycoords=ax.xaxis.label,  # position relative to the main label
            xytext=(0, -1), textcoords="offset points",  # 1 pt below it
            ha="center", va="top", fontsize=DETAIL_SIZE, fontweight="normal", color=grey,
        )
    if y_detail:
        # Move the main label outward to make room for the detail line between it and the axis
        ax.yaxis.labelpad += DETAIL_SIZE * 1.2  # one line of detail text, in points
        # Detail line just right of the (rotated) vertical axis label, in the space just made
        ax.annotate(
            y_detail, xy=(1, 0.5), xycoords=ax.yaxis.label,
            xytext=(1, 0), textcoords="offset points",
            ha="left", va="center", rotation=90, fontsize=DETAIL_SIZE, fontweight="normal", color=grey,
        )


def label_line(ax, line, text):
    """Write a label directly at the right-hand end of a line (preferred over a legend)."""
    x_values, y_values = line.get_data()  # the points the line was drawn through
    return ax.annotate(
        text, xy=(x_values[-1], y_values[-1]),  # the last point of the line
        xytext=(LINE_LABEL_GAP_PT, 0), textcoords="offset points",  # a small gap to the right
        ha="left", va="center",
        fontsize=LABEL_SIZE, fontfamily=style.active_fonts["narrow"], color=colors.BLACK,
        annotation_clip=False,  # keep the label visible even outside the plotting area
    )


def annotate(ax, text, xy, text_xy=None):
    """Add a plain-language annotation.

    xy: the data point the annotation is about.
    text_xy: where the text goes (in data coordinates). If given, a thin line joins it to xy;
    if not, the text is written at xy.
    """
    arrow = None  # no connecting line by default
    if text_xy is not None:
        arrow = {"arrowstyle": "-", "color": colors.BLACK, "linewidth": 0.57}  # thin 0.2 mm line
    else:
        text_xy = xy  # no separate position: write the text at the point itself
    return ax.annotate(
        text, xy=xy, xytext=text_xy, arrowprops=arrow,
        fontsize=ANNOTATION_SIZE, color=colors.BLACK, fontweight="normal",
        fontstyle="italic",  # italic: the closest Arial style to the preferred handwritten font (Uberhand Pro)
    )