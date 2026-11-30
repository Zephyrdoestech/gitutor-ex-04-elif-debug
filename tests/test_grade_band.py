from src.grade_band import grade_band


def test_top_band_reachable():
    assert grade_band(95) == "A"
    assert grade_band(90) == "A"


def test_middle_band():
    assert grade_band(80) == "B"
    assert grade_band(65) == "C"


def test_failing_band():
    assert grade_band(59) == "F"
