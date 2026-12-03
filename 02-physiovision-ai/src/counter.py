"""Two-threshold repetition counter with hysteresis."""
class RepCounter:
    def __init__(self, exercise="curl", low_threshold=55, high_threshold=155):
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
        if self.exercise == "curl":
            if angle < self.low:
                self.phase = "contracted"
            elif angle > self.high and self.phase == "contracted":
                self.count += 1
                self.phase = "extended"
        elif self.exercise == "squat":
            if angle < self.low:
                self.phase = "down"
            elif angle > self.high and self.phase == "down":
                self.count += 1
                self.phase = "up"
        else:
            raise ValueError("exercise must be 'curl' or 'squat'")
        return self.count
