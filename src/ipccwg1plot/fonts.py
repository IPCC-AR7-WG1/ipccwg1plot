"""Fonts for IPCC AR7 WGI graphs (see docs/style_spec.md, section 2)."""

import warnings  # to show a warning (not an error) when a font is missing

# matplotlib's tool for finding fonts on the computer
from matplotlib import font_manager

FONT = "Arial"  # main font for all text (guide p. 15)
NARROW_FONT = "Arial Narrow"  # font for tick labels, line labels and legend labels (guide p. 15)
LAST_RESORT_FONT = "DejaVu Sans"  # ships with matplotlib, so it is always available


def font_available(name):
    """Return True if a font with this family name is installed and matplotlib can use it."""
    try:
        # Look for the font; fallback_to_default=False makes matplotlib raise an error instead of substituting
        font_manager.findfont(font_manager.FontProperties(family=name), fallback_to_default=False)
        return True  # found it
    except ValueError:
        return False  # not installed (or not known to matplotlib)


def resolve_fonts():
    """Work out which fonts to use on this computer, warning about any substitutes.

    Returns a dictionary: {"main": <font for normal text>, "narrow": <font for small labels>}.
    """
    # Main font: Arial if installed, otherwise matplotlib's own font
    if font_available(FONT):
        main = FONT
    else:
        main = LAST_RESORT_FONT
        warnings.warn(
            f"'{FONT}' is not installed, so '{main}' is used instead. "
            f"Figures will not match the IPCC style guide until '{FONT}' is installed.",
            stacklevel=2,  # point the warning at the code that called this function
        )

    # Narrow font: Arial Narrow if installed, otherwise the main font chosen above
    if font_available(NARROW_FONT):
        narrow = NARROW_FONT
    else:
        narrow = main
        warnings.warn(
            f"'{NARROW_FONT}' is not installed, so '{narrow}' is used for tick and line labels instead. "
            f"Install '{NARROW_FONT}' to match the IPCC style guide.",
            stacklevel=2,
        )

    return {"main": main, "narrow": narrow}