"""Create correctly sized IPCC figures with styled panels (see docs/style_spec.md, sections 1, 3.1 and 5)."""

import matplotlib.pyplot as plt

from . import colors, sizes, style


def make_figure(size="presentation", panels=(1, 1), height_mm=None, background=False):
    """Create an IPCC-styled figure and its panels.

    size: "presentation" (default), "full_page" or "single_column".
    panels: (rows, columns) of panels, e.g. (1, 2) for two panels side by side.
    height_mm: optional height for "full_page" or "single_column" (up to 225 mm).
    background: True to give every panel the light grey background box.

    Returns (fig, axes). axes is a single panel when there is one panel, otherwise a
    list of panels in reading order (left to right, then top to bottom).
    """
    # Load the style sheet and fonts if that has not happened yet
    if style.active_fonts is None:
        style.apply_style()
    narrow_font = style.active_fonts["narrow"]  # font for tick labels

    # Work out the figure size in inches from the preset (this also checks the inputs)
    width_in, height_in = sizes.figure_size(size, height_mm)

    # Create the figure; "constrained" layout fits labels inside the figure automatically
    fig = plt.figure(figsize=(width_in, height_in), layout="constrained")

    # Remember the size in mm so the save checks can use it later
    fig.ipcc_size_mm = (width_in * sizes.MM_PER_INCH, height_in * sizes.MM_PER_INCH)

    # Choose the panel box colour and the matching axis grey
    box_colour = colors.LIGHT_GREY_BACKGROUND if background else colors.WHITE
    axis_grey = colors.AXIS_GREY_ON_LIGHT_GREY if background else colors.AXIS_GREY_ON_WHITE

    # One "subfigure" per panel: a box that holds the panel together with its title and axis labels
    rows, cols = panels
    boxes = fig.subfigures(rows, cols, squeeze=False, wspace=0.02, hspace=0.02)

    axes = []  # collect the panels in reading order
    for row in range(rows):
        for col in range(cols):
            box = boxes[row][col]
            box.set_facecolor(box_colour)  # colour the whole panel box (white or light grey)
            ax = box.subplots()  # one panel inside the box
            style_panel(ax, box_colour, axis_grey, narrow_font)
            axes.append(ax)

    # A single panel is returned on its own, several panels as a list
    if len(axes) == 1:
        return fig, axes[0]
    return fig, axes


def style_panel(ax, box_colour, axis_grey, narrow_font):
    """Apply the panel colours and the narrow tick font to one panel."""
    ax.set_facecolor(box_colour)  # plotting area matches the panel box
    for spine in ax.spines.values():
        spine.set_color(axis_grey)  # axis lines in the matching grey
    ax.tick_params(colors=axis_grey, labelcolor=colors.BLACK)  # tick marks grey, tick labels black
    ax.tick_params(labelfontfamily=narrow_font)  # tick labels in Arial Narrow
    ax.xaxis.label.set_color(axis_grey)  # horizontal axis label in the matching grey
    ax.yaxis.label.set_color(axis_grey)  # vertical axis label in the matching grey


def set_header_height(fig, height_mm):
    """Keep the top height_mm of the figure free for the headline and subhead."""
    fig_height_mm = fig.ipcc_size_mm[1]  # total figure height in mm
    top = 1 - height_mm / fig_height_mm  # where the panels may end, as a fraction of the height
    fig.get_layout_engine().set(rect=(0, 0, 1, top))  # panels are laid out below this line