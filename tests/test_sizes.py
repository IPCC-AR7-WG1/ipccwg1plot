import pytest

from ipccwg1plot import sizes


def test_unit_conversions():
    assert sizes.mm_to_inches(25.4) == 1  # 25.4 mm is one inch
    assert sizes.mm_to_points(25.4) == 72  # one inch is 72 points
    assert round(sizes.mm_to_points(0.2), 2) == 0.57  # minimum colour line width from the spec


def test_presets_in_inches():
    assert sizes.figure_size() == (180 / 25.4, 100 / 25.4)  # default is the presentation format
    assert sizes.figure_size("full_page") == (180 / 25.4, 225 / 25.4)
    assert sizes.figure_size("single_column") == (88 / 25.4, 100 / 25.4)


def test_custom_height():
    assert sizes.figure_size("single_column", height_mm=150) == (88 / 25.4, 150 / 25.4)


def test_unknown_size_is_rejected():
    with pytest.raises(ValueError):
        sizes.figure_size("a4")


def test_presentation_height_is_fixed():
    with pytest.raises(ValueError):
        sizes.figure_size("presentation", height_mm=120)


def test_height_above_maximum_is_rejected():
    with pytest.raises(ValueError):
        sizes.figure_size("full_page", height_mm=230)