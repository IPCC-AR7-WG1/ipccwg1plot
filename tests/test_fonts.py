import pytest

from ipccwg1plot import fonts


def test_bundled_font_is_found():
    assert fonts.font_available("DejaVu Sans")  # ships with matplotlib, so it is always there


def test_missing_font_is_not_found():
    assert not fonts.font_available("No Such Font 12345")  # a made-up name must not be found


def test_fallback_when_fonts_are_missing(monkeypatch):
    # Pretend that neither Arial nor Arial Narrow is installed
    monkeypatch.setattr(fonts, "font_available", lambda name: name == fonts.LAST_RESORT_FONT)
    with pytest.warns(UserWarning):  # a warning must be shown
        result = fonts.resolve_fonts()
    assert result == {"main": "DejaVu Sans", "narrow": "DejaVu Sans"}  # both fall back


def test_arial_used_when_installed(monkeypatch):
    # Pretend that both fonts are installed
    monkeypatch.setattr(fonts, "font_available", lambda name: True)
    assert fonts.resolve_fonts() == {"main": "Arial", "narrow": "Arial Narrow"}


def test_narrow_falls_back_to_arial(monkeypatch):
    # Pretend that Arial is installed but Arial Narrow is not
    monkeypatch.setattr(fonts, "font_available", lambda name: name != fonts.NARROW_FONT)
    with pytest.warns(UserWarning):
        result = fonts.resolve_fonts()
    assert result == {"main": "Arial", "narrow": "Arial"}  # narrow labels use Arial instead