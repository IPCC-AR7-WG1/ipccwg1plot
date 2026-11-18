import subprocess  # to run Python in a fresh process
import sys  # to find the Python that is running the tests

import ipccwg1plot  # import the package exactly as an author would


def test_version():
    assert ipccwg1plot.__version__ == "0.1.0"  # passes only if the package installed and imported correctly


def test_public_functions_available():
    for name in ipccwg1plot.__all__:
        assert hasattr(ipccwg1plot, name), f"ipccwg1plot.{name} is missing"  # everything listed is importable


def test_style_applied_on_import():
    # Fresh Python process, so no earlier test has applied the style already
    code = (
        "import matplotlib; matplotlib.use('Agg'); "  # no windows
        "import warnings; warnings.simplefilter('ignore'); "  # hide font warnings
        "import ipccwg1plot, matplotlib.pyplot as plt; "
        "print(plt.rcParams['axes.labelsize'], plt.rcParams['savefig.format'])"
    )
    result = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True)
    assert result.stdout.split() == ["8.0", "svg"]  # IPCC values, not matplotlib's defaults