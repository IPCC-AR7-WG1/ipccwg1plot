import warnings

import matplotlib.pyplot as plt

from ipccwg1plot import figure, save, style, text


def setup_function():
    """Before each test: apply the style quietly."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        style.apply_style()


def teardown_function():
    plt.close("all")  # free memory after each test


def make_simple_figure():
    """A small finished figure to save."""
    fig, ax = figure.make_figure()
    text.add_headline(fig, "Headline")
    ax.plot([0, 1], [0, 1])
    return fig


def save_quietly(*args, **kwargs):
    """Save without printing the check warnings."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return save.save_figure(*args, **kwargs)


def test_svg_by_default(tmp_path):  # tmp_path: a temporary folder pytest creates and removes
    saved = save_quietly(make_simple_figure(), "fig_test", folder=tmp_path)
    assert saved == [tmp_path / "fig_test.svg"]  # only the SVG
    assert (tmp_path / "fig_test.svg").exists()


def test_png_on_request(tmp_path):
    save_quietly(make_simple_figure(), "fig_test", folder=tmp_path, png=True)
    assert (tmp_path / "fig_test.svg").exists()  # SVG still saved
    assert (tmp_path / "fig_test.png").exists()  # plus the PNG


def test_folder_is_created(tmp_path):
    save_quietly(make_simple_figure(), "fig_test", folder=tmp_path / "figures" / "chapter2")
    assert (tmp_path / "figures" / "chapter2" / "fig_test.svg").exists()


def test_svg_keeps_text_editable(tmp_path):
    save_quietly(make_simple_figure(), "fig_test", folder=tmp_path)
    svg = (tmp_path / "fig_test.svg").read_text(encoding="utf-8")
    assert "Headline" in svg  # the headline is stored as real text, not as drawn shapes


def test_svg_keeps_exact_size(tmp_path):
    save_quietly(make_simple_figure(), "fig_test", folder=tmp_path)
    svg = (tmp_path / "fig_test.svg").read_text(encoding="utf-8")
    assert 'width="510.236' in svg  # 180 mm = 510.24 pt: the figure was not cropped