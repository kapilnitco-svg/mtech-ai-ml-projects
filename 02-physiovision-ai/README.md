# PhysioVision AI: Pose Estimation and Repetition Counting

A webcam/video prototype that detects body landmarks with MediaPipe Pose, estimates a selected joint angle, and counts repetitions using a configurable movement cycle.

## Scope and safety
This is an educational computer-vision prototype, not a medical device or rehabilitation prescription. Pose estimates can be wrong due to camera angle, clothing, lighting, occlusion, or body position. It must not diagnose injury, assess clinical recovery, or replace a physiotherapist. Stop if an exercise causes pain and follow qualified clinical guidance.

## Setup
Use Python 3.10 or 3.11 for best compatibility with the computer-vision dependencies.
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py --source 0 --exercise curl
```
For a video file: `python app.py --source path/to/video.mp4 --exercise squat`.

## Supported prototypes
- `curl`: elbow angle using shoulder, elbow, wrist landmarks
- `squat`: knee angle using hip, knee, ankle landmarks

The counter uses two angle thresholds and a simple state machine. Tune thresholds for the camera view and movement; the defaults are only starting points.

## Evaluation plan
Record consented test clips with varied lighting, camera positions, and body types. Compare automatic counts against manually annotated repetitions. Report count MAE, count error rate, and landmark visibility rate. Do not call these metrics clinical accuracy.
