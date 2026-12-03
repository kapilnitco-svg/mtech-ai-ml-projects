"""Geometry helpers for pose landmark angles."""
import math


def calculate_angle(a, b, c):
    """Return angle ABC in degrees; each point is an (x, y) pair."""
    ba = (a[0] - b[0], a[1] - b[1])
    bc = (c[0] - b[0], c[1] - b[1])
    denom = math.hypot(*ba) * math.hypot(*bc)
    if denom == 0:
        return None
    cosine = sum(x * y for x, y in zip(ba, bc)) / denom
    cosine = max(-1.0, min(1.0, cosine))
    return math.degrees(math.acos(cosine))
