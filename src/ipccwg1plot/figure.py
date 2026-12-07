"""Create correctly sized IPCC figures with styled panels (see docs/style_spec.md, sections 1, 3.1 and 5)."""

import matplotlib.pyplot as plt  # matplotlib's main interface; used to create the figure
from matplotlib.figure import Figure  # matplotlib's figure class, extended below
from matplotlib.layout_engine import ConstrainedLayoutEngine  # the automatic layout

from . import colors, sizes, style  # colour values, figure sizes and the style sheet

MARGIN_MM = 2  # gap between the figure's top edge and the headline, and below the subhead
SUBHEAD_GAP_MM = 1  # gap between the headline and the subhead
LABEL_GAP_PT = 4  # space on each side of a y-axis label: panel edge | gap | label | gap | tick labels



class IPCCFigure(Figure):
    """A matplotlib figure that finishes the IPCC layout each time it is drawn.

    It centres the y-axis labels and places the headline and subhead. Doing this at drawing time
    means it measures the real text in the real font, and still works if labels are added later.
    """

    def draw(self, renderer):
        # Only while the layout is live: when saving, matplotlib lays the figure out once, then freezes it
        if isinstance(self.get_layout_engine(), ConstrainedLayoutEngine):
            centre_y_labels(self, renderer)
            if getattr(self, "ipcc_header", None) is not None:  # set by add_headline()
                layout_header(self, renderer)
        super().draw(renderer)  # then draw everything as usual


def make_figure(size="presentation", panels=(1, 1), height_mm=None, background=False):
    """Create an IPCC-styled figure and its panels.

    size: "presentation" (default), "full_page" or "single_column".
    panels: (rows, columns) of panels, e.g. (1, 2) for two panels side by side.
    height_mm: optional height for "full_page" or "single_column" (up to 225 mm).
    background: True for a light grey graph area (inside the axes) in every panel; default white.

    Returns (fig, axes). axes is a single panel when there is one panel, otherwise a
    list of panels in reading order (left to right, then top to bottom).
    """
    # Load the style sheet and fonts if that has not happened yet
    if style.active_fonts is None:
        style.apply_style()
    narrow_font = style.active_fonts["narrow"]  # font for tick labels

    # Work out the figure size in inches from the preset (this also checks the inputs)
    width_in, height_in = sizes.figure_size(size, height_mm)

    # Create the figure (as an IPCCFigure); "constrained" layout fits labels inside the figure automatically
    fig = plt.figure(figsize=(width_in, height_in), layout="constrained", FigureClass=IPCCFigure)
    fig.get_layout_engine().set(w_pad=LABEL_GAP_PT / 72)  # space between each panel's edge and its y-axis label

    # Remember the size in mm so the save checks can use it later
    fig.ipcc_size_mm = (width_in * sizes.MM_PER_INCH, height_in * sizes.MM_PER_INCH)

    # Choose the graph-area colour and the matching axis grey
    area_colour = colors.LIGHT_GREY_BACKGROUND if background else colors.WHITE
    axis_grey = colors.AXIS_GREY_ON_LIGHT_GREY if background else colors.AXIS_GREY_ON_WHITE

    # One "subfigure" per panel: an invisible cell that holds the panel with its title and axis labels
    rows, cols = panels
    cells = fig.subfigures(rows, cols, squeeze=False, wspace=0.02, hspace=0.02)

    axes = []  # collect the panels in reading order
    for row in range(rows):
        for col in range(cols):
            ax = cells[row][col].subplots()  # one panel inside the cell
            style_panel(ax, area_colour, axis_grey, narrow_font)
            axes.append(ax)
    fig.ipcc_panels = axes  # remember the panels; the headline lines up with the first one

    # A single panel is returned on its own, several panels as a list
    if len(axes) == 1:
        return fig, axes[0]
    return fig, axes


def style_panel(ax, area_colour, axis_grey, narrow_font):
    """Apply the graph-area colour, axis colours and narrow tick font to one panel."""
    ax.set_facecolor(area_colour)  # graph area: white or light grey
    for spine in ax.spines.values():
        spine.set_color(axis_grey)  # axis lines in the matching grey
    ax.tick_params(colors=axis_grey, labelcolor=colors.BLACK)  # tick marks grey, tick labels black
    ax.tick_params(labelfontfamily=narrow_font)  # tick labels in Arial Narrow
    ax.xaxis.label.set_color(axis_grey)  # horizontal axis label in the matching grey
    ax.yaxis.label.set_color(axis_grey)  # vertical axis label in the matching grey


def centre_y_labels(fig, renderer):
    """Put exactly LABEL_GAP_PT of space between each y-axis label (with its detail line) and the tick labels.

    The layout already leaves LABEL_GAP_PT between the panel's edge and the label, so the label ends up centred.
    """
    fig.get_layout_engine().execute(fig)  # lay out the panels so the label positions are known
    gap_px = LABEL_GAP_PT / 72 * fig.dpi  # the wanted space, in pixels
    for ax in fig.ipcc_panels:
        label = ax.yaxis.label
        tick_labels = [t for t in ax.get_yticklabels() if t.get_text()]  # tick labels that are shown
        if not label.get_text() or not tick_labels:
            continue  # nothing to centre in this panel
        ax.yaxis.get_tightbbox(renderer)  # moves the label to its place for the current layout
        right_px = label.get_window_extent(renderer).x1  # right edge of the label
        detail = getattr(ax, "ipcc_y_detail", None)  # optional detail line, from set_axis_labels()
        if detail is not None:
            right_px = max(right_px, detail.get_window_extent(renderer).x1)  # right edge of the detail line
        ticks_px = min(t.get_window_extent(renderer).x0 for t in tick_labels)  # left edge of the tick labels
        space_px = ticks_px - right_px  # current space between label and tick labels
        ax.yaxis.labelpad += (gap_px - space_px) * 72 / fig.dpi  # move the label out (or in) by the difference


def set_header_height(fig, height_mm):
    """Keep the top height_mm of the figure free for the headline and subhead."""
    fig_height_mm = fig.ipcc_size_mm[1]  # total figure height in mm
    top = 1 - height_mm / fig_height_mm  # where the panels may end, as a fraction of the height
    fig.get_layout_engine().set(rect=(0, 0, 1, top))  # panels are laid out below this line


def _mm_to_pixels(fig, mm):
    """Convert a distance in mm to pixels on this figure."""
    return mm / sizes.MM_PER_INCH * fig.dpi  # mm -> inches -> pixels


def wrap_text(text_object, text, max_width_px, renderer):
    """Write text into text_object, breaking lines so that no line is wider than max_width_px."""
    words = text.split()  # the text, word by word
    lines = [words[0]]  # start the first line with the first word
    for word in words[1:]:
        text_object.set_text(lines[-1] + " " + word)  # try adding the next word to the current line
        if text_object.get_window_extent(renderer).width > max_width_px:
            lines.append(word)  # too wide: start a new line with this word
        else:
            lines[-1] += " " + word  # fits: keep the word on the current line
    text_object.set_text("\n".join(lines))  # put the wrapped text back


def layout_header(fig, renderer):
    """Line up the headline and subhead with the first panel's y-axis line, wrap them, and keep space for them."""
    header = fig.ipcc_header  # {"headline": ..., "subhead": ..., "texts": [...]} from add_headline()
    fig.get_layout_engine().execute(fig)  # lay out the panels first, so the y-axis position is known

    left_px = fig.ipcc_panels[0].get_window_extent(renderer).x0  # first panel's y-axis line, in pixels
    margin_px = _mm_to_pixels(fig, MARGIN_MM)
    max_width_px = fig.bbox.width - left_px - margin_px  # from the y-axis line to the right margin
    x = left_px / fig.bbox.width  # as a fraction of the figure width

    top_px = fig.bbox.height - margin_px  # the headline's top edge, in pixels
    for text_object, text in zip(header["texts"], [header["headline"], header["subhead"]]):
        text_object.set_position((x, top_px / fig.bbox.height))  # place the text's top-left corner
        wrap_text(text_object, text, max_width_px, renderer)  # break long text onto several lines
        bottom_px = text_object.get_window_extent(renderer).y0  # lowest point of this text
        top_px = bottom_px - _mm_to_pixels(fig, SUBHEAD_GAP_MM)  # the next text starts just below

    # Keep the space from the top of the figure down to the last text, plus a margin, free of panels
    header_mm = (fig.bbox.height - bottom_px) / fig.dpi * sizes.MM_PER_INCH + MARGIN_MM
    set_header_height(fig, header_mm)