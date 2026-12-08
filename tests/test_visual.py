"""Visual check: the quick start figure must look exactly like the stored reference image.

Runs only when RUN_VISUAL_TEST=1 (set in GitHub Actions for one Linux job). Everywhere else it is skipped.
"""

import os  # to read the RUN_VISUAL_TEST setting
import warnings  # to silence font warnings
from pathlib import Path  # to build file paths

import matplotlib.pyplot as plt  # to set the font and close the figure
import numpy as np  # for the example data
import pytest  # for skipping and failing the test
from matplotlib.testing.compare import compare_images  # compares two images

import ipccwg1plot as ip  # the package, used exactly as an author would
from ipccwg1plot import style  # to fix the fonts for this test

BASELINE = Path(__file__).parent / "baseline" / "quickstart.png"  # the stored reference image
RESULTS = Path("visual-results")  # where the new image (and any difference image) is written

# Skip this whole file unless RUN_VISUAL_TEST=1
pytestmark = pytest.mark.skipif(
    os.environ.get("RUN_VISUAL_TEST") != "1",
    reason="visual check runs only in the Linux CI job (set RUN_VISUAL_TEST=1 to run it)",
)


def draw_quickstart():
    """Draw the README quick start figure."""
    years = np.arange(1850, 2025)  # 1850 to 2024
    temperature = (years - 1850) ** 2 / 25000  # example data (no randomness, so always identical)
    fig, ax = ip.make_figure()
    ip.add_headline(fig, "Global surface temperature has risen since 1850",
                    subhead="Annual mean, relative to 1850–1900 (imaginary, placeholder data)")
    ip.plot_historical(ax, years, temperature, label="Observed")
    ip.set_axis_labels(ax, y="Temperature change", y_detail="relative to 1850–1900 (°C)")
    return fig


def test_quickstart_matches_reference():
    # Apply the style, then use matplotlib's bundled font everywhere, so the result never
    # depends on which fonts happen to be installed on the test computer
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        style.apply_style()
    style.active_fonts = {"main": "DejaVu Sans", "narrow": "DejaVu Sans"}
    plt.rcParams["font.family"] = "DejaVu Sans"

    # Draw the figure and save it as PNG (100 dpi keeps the reference image small)
    fig = draw_quickstart()
    RESULTS.mkdir(exist_ok=True)
    result = RESULTS / "quickstart.png"
    fig.savefig(result, format="png", dpi=100)
    plt.close(fig)

    # First run: there is no reference image yet
    if not BASELINE.exists():
        pytest.fail(f"No reference image yet. Check {result}; if it looks right, copy it to {BASELINE}.")

    # Compare with the reference; tol=1 allows only tiny anti-aliasing differences
    difference = compare_images(str(BASELINE), str(result), tol=1)
    assert difference is None, f"The figure looks different from the reference image: {difference}"