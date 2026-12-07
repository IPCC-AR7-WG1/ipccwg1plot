"""Headlines, panel titles, axis labels, line labels and annotations (see docs/style_spec.md, sections 2 and 6)."""

import string

from . import colors, style  # colour values and the active fonts

HEADLINE_SIZE = 14  # headline: Arial Bold 14 pt
SUBHEAD_SIZE = 10  # subhead: Arial 10 pt
LABEL_SIZE = 7  # line labels: Arial Narrow 7 pt
ANNOTATION_SIZE = 8  # annotations: Arial italic 8 pt (closest to the preferred handwritten style)
DETAIL_SIZE = 8  # axis label detail line: Arial 8 pt, regular
LINE_LABEL_GAP_PT = 3  # gap between the end of a line and its label, in points


def add_headline(fig, headline, subhead=None):
    """Add the headline (and optional subhead) at the top of the figure.

    They line up with the first panel's y-axis line, wrap to fit the figure width,
    and the panels move down to make room. The exact placement happens each time the figure is drawn.
    """
    head = fig.text(
        0, 1, headline,  # temporary position; placed properly when the figure is drawn
        fontsize=HEADLINE_SIZE, fontweight="bold", color=colors.BLACK,
        ha="left", va="top",  # anchor the text by its top-left corner
    )
    head.set_in_layout(False)  # the layout must not move the panels around this text
    texts = [head]

    if subhead:  # optional subhead: regular weight, black
        sub = fig.text(0, 1, subhead, fontsize=SUBHEAD_SIZE, color=colors.BLACK, ha="left", va="top")
        sub.set_in_layout(False)
        texts.append(sub)

    # Remember the texts; IPCCFigure places them every time the figure is drawn
    fig.ipcc_header = {"headline": headline, "subhead": subhead, "texts": texts}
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
        # Make room for the detail line between the main label and the tick labels
        # (the exact spacing is then set when the figure is drawn)
        ax.yaxis.labelpad += DETAIL_SIZE * 1.2  # one line of detail text, in points
        # Detail line just right of the (rotated) vertical axis label
        ax.ipcc_y_detail = ax.annotate(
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


def add_legend(ax, **kwargs):
    """Add a legend with labels in Arial Narrow 7 pt, black.

    Use this only when lines cannot be labelled directly with label_line (the guide prefers direct labels).
    Any extra arguments are passed to matplotlib's ax.legend, e.g. loc="upper left".
    Returns the legend.
    """
    return ax.legend(
        prop={"family": style.active_fonts["narrow"], "size": LABEL_SIZE},  # Arial Narrow 7 pt
        labelcolor=colors.BLACK,  # black labels
        **kwargs,
    )