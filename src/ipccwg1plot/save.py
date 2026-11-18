"""Save figures in the formats the TSU needs (see docs/style_spec.md, section 7)."""

from pathlib import Path

from .checks import check_figure


def save_figure(fig, name, folder=".", png=False):
    """Check the figure, then save it as SVG (and optionally PNG as well).

    name: file name WITHOUT extension, e.g. "fig_2_11".
    folder: where to save; created if it does not exist. Default: the current folder.
    png: True to also save a PNG at 300 dpi.

    Returns the list of saved file paths.
    """
    check_figure(fig)  # warn about anything that breaks the guide (the figure is still saved)

    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)  # create the folder if needed

    formats = ["svg", "png"] if png else ["svg"]  # SVG always; PNG only on request
    saved = []
    for file_format in formats:
        path = folder / f"{name}.{file_format}"  # e.g. figures/fig_2_11.svg
        fig.savefig(path, format=file_format, bbox_inches=None)  # bbox_inches=None: keep the exact size
        saved.append(path)
    return saved