"""Settings shared by all tests; pytest runs this file automatically before any test."""

import matplotlib

matplotlib.use("Agg")  # draw in memory only: no windows, so tests never depend on Tk or a screen