import ipccwg1plot  # import the package exactly as an author would


def test_version():  # pytest automatically runs every function whose name starts with "test_"
    assert ipccwg1plot.__version__ == "0.1.0"  # passes only if the package installed and imported correctly