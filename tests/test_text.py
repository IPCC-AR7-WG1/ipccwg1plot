import warnings

import matplotlib.pyplot as plt
import pytest
from matplotlib.colors import to_hex  # any matplotlib colour -> hex code

from ipccwg1plot import colors, figure, style, text


def setup_function():
    """Before each test: apply the style quietly (fonts are tested in test_fonts.py)."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        style.apply_style()


def teardown_function():
    plt.close("all")  # free memory after each test


def test_headline_style_and_memory():
    fig, _ = figure.make_figure()
    head = text.add_headline(fig, "Temperatures are rising")
    assert head.get_fontsize() == 14  # 14 pt
    assert head.get_fontweight() == "bold"  # bold
    assert head.get_color() == colors.BLACK  # black
    assert fig.ipcc_headline == "Temperatures are rising"  # remembered for the save checks


def test_long_headline_is_wrapped():
    fig, _ = figure.make_figure(size="single_column")  # narrow figure, so wrapping is needed
    head = text.add_headline(fig, "A very long headline that cannot possibly fit on one line of a narrow figure")
    fig.canvas.draw()  # the headline is placed and wrapped when the figure is drawn
    assert "\n" in head.get_text()  # broken onto several lines


def test_subhead_style():
    fig, _ = figure.make_figure()
    text.add_headline(fig, "Headline", subhead="Subhead text")
    sub = next(t for t in fig.texts if t.get_text() == "Subhead text")  # find the subhead
    assert sub.get_fontsize() == 10  # 10 pt
    assert sub.get_fontweight() == "normal"  # regular weight


def test_panels_stay_below_headline():
    fig, ax = figure.make_figure()
    text.add_headline(fig, "Headline", subhead="Subhead")
    fig.canvas.draw()  # run the layout
    renderer = fig.canvas.get_renderer()
    lowest_text = min(t.get_window_extent(renderer).y0 for t in fig.texts)  # bottom of the subhead
    panel_top = ax.get_tightbbox(renderer).y1  # top of the panel, including its title
    assert panel_top < lowest_text  # no overlap


def test_panel_titles_get_letters():
    _, axes = figure.make_figure(panels=(1, 3))
    text.add_panel_titles(axes, ["First", "Second", "Third"])
    assert [ax.get_title(loc="left") for ax in axes] == ["a) First", "b) Second", "c) Third"]


def test_single_panel_title():
    _, ax = figure.make_figure()
    text.add_panel_titles(ax, "Only panel")
    assert ax.get_title(loc="left") == "a) Only panel"


def test_wrong_number_of_titles_is_rejected():
    _, axes = figure.make_figure(panels=(1, 2))
    with pytest.raises(ValueError):
        text.add_panel_titles(axes, ["Only one title"])


def test_axis_labels_with_details():
    _, ax = figure.make_figure()
    text.set_axis_labels(ax, x="Year", y="Temperature", y_detail="relative to 1850-1900 (°C)")
    assert ax.get_xlabel() == "Year"  # main labels set
    assert ax.get_ylabel() == "Temperature"
    detail = next(t for t in ax.texts if t.get_text() == "relative to 1850-1900 (°C)")  # find it
    assert detail.get_fontweight() == "normal"  # detail line is regular, not bold
    assert detail.get_color() == colors.AXIS_GREY_ON_WHITE  # same grey as the main label


def test_line_label_at_end_of_line():
    _, ax = figure.make_figure()
    (line,) = ax.plot([2000, 2010, 2020], [0.1, 0.5, 0.9])
    text.label_line(ax, line, "Observed")
    label = ax.texts[-1]
    assert label.get_text() == "Observed"
    assert label.xy == (2020, 0.9)  # placed at the last point of the line
    assert label.get_fontsize() == 7  # 7 pt
    assert label.get_fontfamily() == [style.active_fonts["narrow"]]  # Arial Narrow (or substitute)
    assert label.get_color() == colors.BLACK  # black


def test_annotation_with_and_without_line():
    _, ax = figure.make_figure()
    plain = text.annotate(ax, "Volcanic eruption", xy=(1991, -0.3))
    linked = text.annotate(ax, "Volcanic eruption", xy=(1991, -0.3), text_xy=(1995, -0.5))
    assert plain.arrow_patch is None  # no connecting line
    assert linked.arrow_patch is not None  # thin line from the text to the point
    assert plain.get_fontsize() == 8  # 8 pt
    assert plain.get_fontstyle() == "italic"  # Arial italic




def test_headline_lines_up_with_first_y_axis():
    fig, axes = figure.make_figure(panels=(1, 2))
    text.add_headline(fig, "Headline", subhead="Subhead")
    text.set_axis_labels(axes[0], y="Temperature change")  # added after the headline on purpose
    fig.canvas.draw()  # the headline is placed when the figure is drawn
    renderer = fig.canvas.get_renderer()
    y_axis_line = axes[0].get_window_extent(renderer).x0  # first panel's y-axis line
    for t in fig.texts:  # headline and subhead
        assert abs(t.get_window_extent(renderer).x0 - y_axis_line) < 1  # same left edge, within 1 pixel


def test_legend_uses_narrow_font():
    _, ax = figure.make_figure()
    ax.plot([0, 1], [0, 1], label="Observed")
    legend = text.add_legend(ax, loc="upper left")  # extra arguments go to matplotlib
    label = legend.get_texts()[0]
    assert label.get_fontfamily() == [style.active_fonts["narrow"]]  # Arial Narrow (or substitute)
    assert label.get_fontsize() == 7  # 7 pt
    assert to_hex(label.get_color()).upper() == colors.BLACK  # black