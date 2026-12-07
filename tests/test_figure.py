import warnings

import matplotlib.pyplot as plt
from matplotlib.colors import to_rgba

from ipccwg1plot import colors, figure, style


def setup_function():
    """Before each test: apply the style quietly (fonts are tested in test_fonts.py)."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        style.apply_style()


def teardown_function():
    plt.close("all")  # free memory after each test


def test_default_is_presentation_size():
    fig, _ = figure.make_figure()
    width, height = fig.get_size_inches()
    assert round(width * 25.4) == 180  # 180 mm wide
    assert round(height * 25.4) == 100  # 100 mm high
    assert fig.ipcc_size_mm == (180, 100)  # size remembered for the save checks


def test_single_panel_is_returned_on_its_own():
    _, ax = figure.make_figure()
    assert isinstance(ax, plt.Axes)  # one panel, not a list


def test_panels_in_reading_order():
    fig, axes = figure.make_figure(panels=(2, 2))
    assert len(axes) == 4  # 2 x 2 panels
    fig.canvas.draw()  # run the layout so positions are final
    a, b, c = (ax.get_window_extent() for ax in axes[:3])  # panel positions on the figure
    assert a.x0 < b.x0  # a) is left of b)
    assert a.y0 > c.y0  # a) is above c)


def test_white_panel_colours():
    _, ax = figure.make_figure()
    assert ax.get_facecolor() == to_rgba(colors.WHITE)  # white plotting area
    assert ax.spines["left"].get_edgecolor() == to_rgba(colors.AXIS_GREY_ON_WHITE)  # axis grey for white


def test_grey_background_panel_colours():
    _, ax = figure.make_figure(background=True)
    assert ax.get_facecolor() == to_rgba(colors.LIGHT_GREY_BACKGROUND)  # light grey plotting area
    assert ax.spines["left"].get_edgecolor() == to_rgba(colors.AXIS_GREY_ON_LIGHT_GREY)  # darker axis grey
    assert ax.xaxis.label.get_color() == colors.AXIS_GREY_ON_LIGHT_GREY  # axis label grey


def test_tick_labels_use_narrow_font():
    fig, ax = figure.make_figure()
    ax.plot([0, 1], [0, 1])
    fig.canvas.draw()  # create the tick labels
    family = ax.get_xticklabels()[0].get_fontfamily()
    assert family == [style.active_fonts["narrow"]]  # Arial Narrow (or its substitute)


def test_header_space_moves_panels_down():
    fig, ax = figure.make_figure()
    figure.set_header_height(fig, 20)  # keep the top 20 mm free
    fig.canvas.draw()
    panel_top = ax.get_window_extent().y1  # top edge of the panel, in pixels from the bottom
    free_line = fig.bbox.height * (1 - 20 / 100)  # 20 mm below the top of a 100 mm figure
    assert panel_top <= free_line  # the panel stays below the reserved space


def test_no_grey_box_around_panels():
    fig, _ = figure.make_figure(background=True)
    assert fig.subfigs[0].get_facecolor() != to_rgba(colors.LIGHT_GREY_BACKGROUND)  # only the graph area is grey


def test_y_label_centred_between_panel_edge_and_tick_labels():
    fig, axes = figure.make_figure(panels=(1, 2))
    for ax in axes:
        ax.plot([0, 1], [0, 100])
        ax.set_ylabel("Temperature change")
    fig.canvas.draw()  # run the layout
    renderer = fig.canvas.get_renderer()
    ax = axes[1]  # the right-hand panel: its edge is next to the left-hand panel
    edge = fig.subfigs[1].bbox.x0  # left edge of the panel's cell
    label = ax.yaxis.label.get_window_extent(renderer)  # the y-axis label
    ticks = min(t.get_window_extent(renderer).x0 for t in ax.get_yticklabels() if t.get_text())
    space_left = label.x0 - edge  # white space between the panel edge and the label
    space_right = ticks - label.x1  # white space between the label and the tick labels
    assert abs(space_left - space_right) < 1  # equal within 1 pixel