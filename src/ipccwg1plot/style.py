"""Apply the IPCC AR7 WGI style to matplotlib (see docs/style_spec.md)."""

from pathlib import Path

import matplotlib.pyplot as plt

from .fonts import resolve_fonts

# Full path to the style sheet, which sits in the same folder as this file
STYLE_FILE = Path(__file__).parent / "ipccwg1plot.mplstyle"


def apply_style():
    """Load the IPCC style sheet and set the fonts for this computer.

    Returns the fonts in use: {"main": ..., "narrow": ...}.
    """
    plt.style.use(STYLE_FILE)  # set all the defaults from the style sheet
    fonts = resolve_fonts()  # find Arial / Arial Narrow, or substitutes with a warning
    plt.rcParams["font.family"] = fonts["main"]  # use the main font for all text
    return fonts