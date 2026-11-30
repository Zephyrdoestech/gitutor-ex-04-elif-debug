def grade_band(score: float) -> str:
    """Return letter band 'A' (>=90), 'B' (>=75), 'C' (>=60), or 'F'."""
    # Bug: broader threshold >= 60 runs before >= 75 and >= 90.
    if score >= 60:
        return "C"
    elif score >= 75:
        return "B"
    elif score >= 90:
        return "A"
    else:
        return "F"
