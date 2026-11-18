"""Colour values for IPCC AR7 WGI graphs (see docs/style_spec.md, section 3)."""

# Text, axes and backgrounds
BLACK = "#000000"  # all text: headline, subhead, panel titles, tick labels, line and legend labels, annotations
AXIS_GREY_ON_WHITE = "#6E6868"  # axis lines, tick marks and axis labels on a white panel
AXIS_GREY_ON_LIGHT_GREY = "#635F60"  # axis lines, tick marks and axis labels on a light grey panel
WHITE = "#FFFFFF"  # default panel background
LIGHT_GREY_BACKGROUND = "#F2F2F3"  # optional light grey panel background box
NO_DATA = "#CAC7C7"  # areas with no data / not assessed
GRIDLINE = "#CAC7C7"  # very light horizontal gridlines

# Data-visualisation palette (12 colours)
# Default order: used automatically for lines, ordered so neighbouring lines contrast well
DATA = [
    "#112649",  # 1 dark navy
    "#CD9452",  # 2 ochre
    "#96B8CA",  # 3 light blue
    "#9C3122",  # 4 dark red
    "#275C7B",  # 5 teal blue
    "#EAADA0",  # 6 salmon
    "#965E29",  # 7 brown
    "#5492CD",  # 8 IPCC blue
    "#DB7A52",  # 9 orange
    "#F5D0CC",  # 10 pale pink
    "#AE5E53",  # 11 muted red
    "#E2C5A3",  # 12 beige
]

# Same 12 colours in the other order for choosing colours by hand
DATA_ORIGINAL_ORDER = [
    "#112649",
    "#275C7B",
    "#5492CD",
    "#96B8CA",
    "#F5D0CC",
    "#EAADA0",
    "#DB7A52",
    "#AE5E53",
    "#9C3122",
    "#E2C5A3",
    "#CD9452",
    "#965E29",
]

# Palette for 2-4 variables
DATA_2_TO_4 = ["#112649", "#5492CD", "#4E8FCC", "#D5E4EF"]

# AR6 scenarios
AR6 = {
    "SSP5-8.5": "#9A1D20",
    "SSP3-7.0": "#DE2227",
    "SSP2-4.5": "#F89623",
    "SSP1-2.6": "#1A3865",
    "SSP1-1.9": "#00AAD0",
}

# AR7 scenarios (keyed by scenario code)
AR7 = {
    "HL": "#53144D",  # High-to-Low
    "H": "#A41212",  # High
    "M": "#FC7B03",  # Medium
    "ML": "#DEC820",  # Medium-to-Low
    "L": "#6BB250",  # Low
    "LN": "#378896",  # Low-to-Negative
    "VL": "#404CA0",  # Very Low
}

# Full names of the AR7 scenarios, for use in labels
AR7_NAMES = {
    "HL": "High-to-Low",
    "H": "High",
    "M": "Medium",
    "ML": "Medium-to-Low",
    "L": "Low",
    "LN": "Low-to-Negative",
    "VL": "Very Low",
}

# Global Warming Levels (keyed by warming in °C)
GWL = {
    0: {"fill": "#FFFFFF", "line": "#000000", "outline": "#A7A5A5"},  # pre-industrial: white fill with grey outline
    1.5: {"fill": "#EFCBC5", "line": "#C64F3A"},
    2: {"fill": "#EDBFC5", "line": "#B81F3D"},
    3: {"fill": "#D8BCCA", "line": "#78174A"},
    4: {"fill": "#C6B8C8", "line": "#5B164C"},
    5: {"fill": "#B29DB6", "line": "#2A0F2D"},
}