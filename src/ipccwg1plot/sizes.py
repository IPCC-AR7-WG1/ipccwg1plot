"""Figure sizes and unit conversions (see docs/style_spec.md, section 1)."""

MM_PER_INCH = 25.4  # millimetres in one inch
POINTS_PER_INCH = 72  # typographic points in one inch
MAX_HEIGHT_MM = 225  # tallest figure allowed by the guide

# Width and default height of each preset, in millimetres
FIGURE_SIZES_MM = {
    "presentation": (180, 100),  # widescreen slides; the preferred format
    "full_page": (180, 225),  # full report page
    "single_column": (88, 100),  # one report column
}

# Presets whose height authors may change (up to MAX_HEIGHT_MM)
ADJUSTABLE_HEIGHT = ["full_page", "single_column"]


def mm_to_inches(mm):
    """Convert millimetres to inches (matplotlib figure sizes use inches)."""
    return mm / MM_PER_INCH


def mm_to_points(mm):
    """Convert millimetres to points (matplotlib line widths use points)."""
    return mm / MM_PER_INCH * POINTS_PER_INCH


def figure_size(size="presentation", height_mm=None):
    """Return (width, height) in inches for a figure size preset.

    size: "presentation", "full_page" or "single_column".
    height_mm: optional height for "full_page" or "single_column", up to 225 mm.
    """
    # Stop early if the preset name is not one of ours
    if size not in FIGURE_SIZES_MM:
        allowed = ", ".join(FIGURE_SIZES_MM)
        raise ValueError(f"Unknown size '{size}'. Choose one of: {allowed}.")

    # Look up the preset's width and default height
    width_mm, default_height_mm = FIGURE_SIZES_MM[size]

    # No custom height requested: use the preset's default
    if height_mm is None:
        height_mm = default_height_mm
    # A custom height is only allowed for the adjustable presets
    elif size not in ADJUSTABLE_HEIGHT:
        raise ValueError(f"The height of '{size}' is fixed at {default_height_mm} mm.")
    # The custom height must be positive and no taller than the maximum
    elif not 0 < height_mm <= MAX_HEIGHT_MM:
        raise ValueError(f"height_mm must be between 0 and {MAX_HEIGHT_MM} mm, got {height_mm}.")

    # Convert both dimensions to inches for matplotlib
    return (mm_to_inches(width_mm), mm_to_inches(height_mm))