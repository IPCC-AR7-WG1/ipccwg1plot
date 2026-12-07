import re

from ipccwg1plot import colors

HEX = re.compile(r"^#[0-9A-F]{6}$")


def all_colours():
    """Collect every colour value defined in colors.py into one list."""
    values = [
        colors.BLACK,
        colors.AXIS_GREY_ON_WHITE,
        colors.AXIS_GREY_ON_LIGHT_GREY,
        colors.WHITE,
        colors.LIGHT_GREY_BACKGROUND,
        colors.NO_DATA,
        colors.GRIDLINE,
    ]
    values += colors.DATA + colors.DATA_2_TO_4  # palettes
    values += list(colors.AR6.values()) + list(colors.AR7.values())  # scenarios
    for level in colors.GWL.values():  # each warming level has fill, line and maybe outline
        values += list(level.values())
    return values


def test_all_colours_are_valid_hex():
    for value in all_colours():
        assert HEX.match(value), f"Not a valid hex colour: {value}"


def test_black_is_hex():
    assert colors.BLACK == "#000000"  # guide p. 17: black is always written as #000000


def test_palette_sizes():
    assert len(colors.DATA) == 12  # 12-colour data palette
    assert len(colors.DATA_2_TO_4) == 4  # palette for 2-4 variables
    assert len(colors.AR6) == 5  # five SSP scenarios
    assert len(colors.AR7) == 7  # seven AR7 scenarios
    assert len(colors.GWL) == 6  # 0, 1.5, 2, 3, 4, 5 °C


def test_data_palette_order():
    assert colors.DATA[0] == "#112649"  # starts with dark navy (TSU order)
    assert colors.DATA[-1] == "#965E29"  # ends with brown
    assert len(set(colors.DATA)) == 12  # no colour appears twice


def test_palette_2_to_4():
    assert colors.DATA_2_TO_4[2] == "#A3BDE3"  # corrected third colour (TSU)


def test_ar7_names_match_codes():
    assert colors.AR7.keys() == colors.AR7_NAMES.keys()  # every code has a name and vice versa


def test_gwl_lookup_accepts_whole_numbers():
    assert colors.GWL[2] == colors.GWL[2.0]  # authors can write 2 or 2.0