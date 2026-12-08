"""ipccwg1plot: IPCC AR7 WGI graph styling for matplotlib.

Importing the package applies the IPCC style to matplotlib straight away.
"""

__version__ = "0.2.0"  # package version; keep in sync with pyproject.toml

# Modules authors may want to use directly, e.g. colors.AR6["SSP2-4.5"]
from . import colors, sizes

# Functions authors use to build and save a figure, made available as ipccwg1plot.<name>
from .checks import check_figure
from .figure import make_figure
from .lines import plot_historical
from .save import save_figure
from .style import apply_style
from .text import (
    add_headline,
    add_legend,
    add_panel_titles,
    annotate,
    label_line,
    set_axis_labels,
)

# Everything that is part of the public interface (what `from ipccwg1plot import *` brings in)
__all__ = [
    "__version__",
    "add_headline",
    "add_legend",
    "add_panel_titles",
    "annotate",
    "apply_style",
    "check_figure",
    "colors",
    "label_line",
    "make_figure",
    "plot_historical",
    "save_figure",
    "set_axis_labels",
    "sizes",
]

apply_style()  # apply the IPCC style as soon as the package is imported
