import warnings

import matplotlib.pyplot as plt

from ipccwg1plot import colors, style


def apply():
    """Apply the style without showing font warnings (fonts are tested in test_fonts.py)."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return style.apply_style()


def test_style_file_exists():
    assert style.STYLE_FILE.exists()  # the .mplstyle file must ship with the package


def test_text_sizes():
    apply()
    assert plt.rcParams["axes.labelsize"] == 8  # axis labels 8 pt
    assert plt.rcParams["axes.labelweight"] == "bold"  # axis labels bold
    assert plt.rcParams["axes.titlesize"] == 10  # panel titles 10 pt
    assert plt.rcParams["axes.titleweight"] == "bold"  # panel titles bold
    assert plt.rcParams["xtick.labelsize"] == 7  # tick labels 7 pt
    assert plt.rcParams["legend.fontsize"] == 7  # legend labels 7 pt


def test_colours():
    apply()
    assert plt.rcParams["text.color"] == colors.BLACK  # text black
    assert plt.rcParams["axes.labelcolor"] == colors.AXIS_GREY_ON_WHITE  # axis labels grey
    assert plt.rcParams["axes.edgecolor"] == colors.AXIS_GREY_ON_WHITE  # axis lines grey
    assert plt.rcParams["xtick.labelcolor"] == colors.BLACK  # tick labels black
    assert plt.rcParams["grid.color"] == colors.GRIDLINE  # light gridlines


def test_line_colours_follow_data_palette():
    apply()
    cycle = plt.rcParams["axes.prop_cycle"].by_key()["color"]  # colours lines get in turn
    assert [c.upper() for c in cycle] == colors.DATA  # same colours, same order


def test_axes_and_gridlines():
    apply()
    assert not plt.rcParams["axes.spines.top"]  # no top axis line
    assert not plt.rcParams["axes.spines.right"]  # no right axis line
    assert plt.rcParams["axes.grid.axis"] == "y"  # horizontal gridlines only


def test_saving():
    apply()
    assert plt.rcParams["savefig.format"] == "svg"  # SVG by default
    assert plt.rcParams["savefig.dpi"] == 300  # PNG at 300 dpi
    assert plt.rcParams["svg.fonttype"] == "none"  # editable text in SVG


def test_figure_size_is_presentation():
    apply()
    width, height = plt.rcParams["figure.figsize"]
    assert round(width * 25.4) == 180  # 180 mm wide
    assert round(height * 25.4) == 100  # 100 mm high


def test_fonts_returned():
    fonts = apply()
    assert set(fonts) == {"main", "narrow"}  # both fonts reported
    assert plt.rcParams["font.family"] == [fonts["main"]]  # main font set for all text


def test_active_fonts_remembered():
    fonts = apply()  # apply the style quietly (helper defined at the top of this file)
    assert style.active_fonts == fonts  # the choice is stored for other modules to read