from src.angles import calculate_angle
from src.counter import RepCounter


def test_right_angle():
    assert calculate_angle((1, 0), (0, 0), (0, 1)) == 90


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
