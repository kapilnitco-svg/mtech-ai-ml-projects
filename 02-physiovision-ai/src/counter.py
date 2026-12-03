"""Two-threshold repetition counter with hysteresis."""
class RepCounter:
    def __init__(self, exercise="curl", low_threshold=None, high_threshold=None):
        if exercise not in ("curl", "squat"):
            raise ValueError("exercise must be 'curl' or 'squat'")
        # Approximate starting thresholds; calibrate to the camera view/person.
        if low_threshold is None:
            low_threshold = 55 if exercise == "curl" else 100
        if high_threshold is None:
            high_threshold = 150 if exercise == "curl" else 160
        if low_threshold >= high_threshold:
            raise ValueError("low_threshold must be lower than high_threshold")
        self.exercise = exercise
        self.low = low_threshold
        self.high = high_threshold
        self.phase = "up"
        self.count = 0

    def update(self, angle):
        if angle is None:
            return self.count
        if angle < self.low:
            self.phase = "contracted" if self.exercise == "curl" else "down"
        elif angle > self.high and self.phase in ("contracted", "down"):
            self.count += 1
            self.phase = "extended" if self.exercise == "curl" else "up"
        return self.count
