from src.angles import calculate_angle
from src.counter import RepCounter


def test_right_angle():
    assert calculate_angle((1, 0), (0, 0), (0, 1)) == 90


def test_degenerate_angle_returns_none():
    assert calculate_angle((0, 0), (0, 0), (1, 1)) is None


def test_curl_counts_full_cycle():
    counter = RepCounter("curl", 60, 150)
    counter.update(45)
    assert counter.update(165) == 1
    counter.update(40)
    assert counter.update(170) == 2


def test_squat_counts_full_cycle():
    counter = RepCounter("squat", 90, 160)
    counter.update(80)
    assert counter.update(170) == 1


def test_exercise_specific_default_thresholds():
    curl = RepCounter("curl")
    squat = RepCounter("squat")
    assert (curl.low, curl.high) == (55, 150)
    assert (squat.low, squat.high) == (100, 160)


def test_missing_angle_does_not_change_state_or_count():
    counter = RepCounter("curl", 60, 150)
    counter.update(45)
    assert counter.update(None) == 0
    assert counter.phase == "contracted"


def test_invalid_threshold_order_is_rejected():
    try:
        RepCounter("curl", 160, 100)
    except ValueError as exc:
        assert "lower" in str(exc)
    else:
        raise AssertionError("Invalid threshold order should raise ValueError")
