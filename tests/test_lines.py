import warnings

import matplotlib.pyplot as plt

from ipccwg1plot import colors, figure, lines, sizes, style


def setup_function():
    """Before each test: apply the style quietly (fonts are tested in test_fonts.py)."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        style.apply_style()


def teardown_function():
    plt.close("all")  # free memory after each test


def test_historical_line_style():
    _, ax = figure.make_figure()
    line = lines.plot_historical(ax, [1850, 1900, 2020], [0.0, 0.1, 1.1])
    assert line.get_color() == colors.BLACK  # black
    assert line.get_linewidth() == sizes.mm_to_points(0.35)  # 0.35 mm
    assert line.get_zorder() > 2  # drawn above ordinary lines


def test_historical_line_label():
    _, ax = figure.make_figure()
    lines.plot_historical(ax, [1850, 2020], [0.0, 1.1], label="Observed")
    assert ax.texts[-1].get_text() == "Observed"  # label written at the line end


def test_default_line_width_meets_minimum():
    _, ax = figure.make_figure()
    (line,) = ax.plot([0, 1], [0, 1])  # an ordinary colour line using the style default
    assert line.get_linewidth() >= sizes.mm_to_points(lines.MIN_COLOUR_WIDTH_MM)  # at least 0.2 mm