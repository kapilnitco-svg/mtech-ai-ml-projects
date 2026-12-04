"""Real-time pose estimation and repetition-counting demo."""
import argparse

import cv2
import mediapipe as mp

from src.angles import calculate_angle
from src.counter import RepCounter
from src.visibility import choose_visible_side

POSE = mp.solutions.pose
DRAW = mp.solutions.drawing_utils


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", default="0", help="webcam index (0) or video path")
    parser.add_argument("--exercise", choices=["curl", "squat"], default="curl")
    # None lets RepCounter choose exercise-specific calibrated starting values.
    parser.add_argument("--low", type=float, default=None)
    parser.add_argument("--high", type=float, default=None)
    args = parser.parse_args()
    source = int(args.source) if args.source.isdigit() else args.source
    cap = cv2.VideoCapture(source)
    if not cap.isOpened():
        raise SystemExit(f"Could not open video source: {args.source}")

    counter = RepCounter(args.exercise, args.low, args.high)
    with POSE.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5) as pose:
        while cap.isOpened():
            ok, frame = cap.read()
            if not ok:
                break
            image = cv2.cvtColor(cv2.flip(frame, 1), cv2.COLOR_BGR2RGB)
            image.flags.writeable = False
            results = pose.process(image)
            image.flags.writeable = True
            display = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
            angle = None
            if results.pose_landmarks:
                lm = results.pose_landmarks.landmark
                if args.exercise == "curl":
                    left_ids = [
                        POSE.PoseLandmark.LEFT_SHOULDER,
                        POSE.PoseLandmark.LEFT_ELBOW,
                        POSE.PoseLandmark.LEFT_WRIST,
                    ]
                    right_ids = [
                        POSE.PoseLandmark.RIGHT_SHOULDER,
                        POSE.PoseLandmark.RIGHT_ELBOW,
                        POSE.PoseLandmark.RIGHT_WRIST,
                    ]
                else:
                    left_ids = [
                        POSE.PoseLandmark.LEFT_HIP,
                        POSE.PoseLandmark.LEFT_KNEE,
                        POSE.PoseLandmark.LEFT_ANKLE,
                    ]
                    right_ids = [
                        POSE.PoseLandmark.RIGHT_HIP,
                        POSE.PoseLandmark.RIGHT_KNEE,
                        POSE.PoseLandmark.RIGHT_ANKLE,
                    ]
                left_visibility = min(lm[i.value].visibility for i in left_ids)
                right_visibility = min(lm[i.value].visibility for i in right_ids)
                side = choose_visible_side(left_visibility, right_visibility)
                if side is not None:
                    ids = left_ids if side == "left" else right_ids
                    points = [(lm[i.value].x, lm[i.value].y) for i in ids]
                    angle = calculate_angle(*points)
                    counter.update(angle)
                DRAW.draw_landmarks(display, results.pose_landmarks, POSE.POSE_CONNECTIONS)
            cv2.putText(display, f"Exercise: {args.exercise}", (20, 35),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
            cv2.putText(display, f"Reps: {counter.count}", (20, 75),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            if angle is not None:
                cv2.putText(display, f"Angle: {angle:.1f}", (20, 115),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            cv2.imshow("PhysioVision AI - press q to quit", display)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
