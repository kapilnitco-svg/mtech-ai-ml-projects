"""Select the most visible body side for pose-angle estimation."""


def choose_visible_side(left_visibility, right_visibility, minimum=0.5):
    """Return the side with better landmark visibility, or None if neither is reliable."""
    if not 0.0 <= minimum <= 1.0:
        raise ValueError("minimum visibility must be between 0 and 1")
    left_ok = left_visibility >= minimum
    right_ok = right_visibility >= minimum
    if not left_ok and not right_ok:
        return None
    # Prefer the right side on a tie for deterministic behavior.
    return "left" if left_ok and left_visibility > right_visibility else "right"
