import warnings

import matplotlib.pyplot as plt

from ipccwg1plot import checks, figure, style, text


def setup_function():
    """Before each test: apply the style quietly, then pretend Arial and Arial Narrow are in use."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        style.apply_style()
    style.active_fonts = {"main": "Arial", "narrow": "Arial Narrow"}  # so font warnings don't interfere


def teardown_function():
    plt.close("all")  # free memory after each test


def good_figure():
    """A figure that follows every rule: headline, panel titles, default line widths."""
    fig, axes = figure.make_figure(panels=(1, 2))
    text.add_headline(fig, "Headline")
    text.add_panel_titles(axes, ["First", "Second"])
    for ax in axes:
        ax.plot([0, 1], [0, 1])
    return fig


def run(fig):
    """Run the checks without printing the warnings; return the problems found."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return checks.check_figure(fig)


def test_good_figure_has_no_problems():
    assert run(good_figure()) == []


def test_missing_headline():
    fig, _ = figure.make_figure()
    assert any("headline" in p for p in run(fig))


def test_changed_size():
    fig = good_figure()
    fig.set_size_inches(10, 5)  # author resizes the figure by hand
    assert any("size was changed" in p for p in run(fig))


def test_figure_not_from_make_figure():
    fig = plt.figure()  # plain matplotlib figure
    assert any("make_figure" in p for p in run(fig))


def test_missing_panel_title():
    fig, axes = figure.make_figure(panels=(1, 2))
    text.add_headline(fig, "Headline")
    axes[0].set_title("a) Only the first panel has a title")
    assert any("1 of 2 panels" in p for p in run(fig))


def test_thin_lines():
    fig = good_figure()
    fig.axes[0].plot([0, 1], [1, 0], linewidth=0.3, color="#5492CD")  # 0.11 mm colour line: too thin
    fig.axes[1].plot([0, 1], [1, 0], linewidth=0.3, color="#000000")  # 0.11 mm black line: allowed
    problems = run(fig)
    assert len([p for p in problems if "line" in p]) == 1  # only the colour line is reported


def test_substitute_fonts():
    style.active_fonts = {"main": "Arial", "narrow": "Arial"}  # Arial Narrow missing
    assert any("Substitute fonts" in p for p in run(good_figure()))


def test_problems_are_shown_as_warnings():
    fig, _ = figure.make_figure()  # no headline
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        checks.check_figure(fig)
    assert any("headline" in str(w.message) for w in caught)