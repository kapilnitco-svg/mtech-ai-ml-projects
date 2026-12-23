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

For each frame, the app compares left- and right-side landmark visibility and uses the side with the higher visibility when it meets the minimum threshold. If neither side is sufficiently visible, the frame is skipped. The counter uses two angle thresholds and a simple state machine. Tune thresholds for the camera view and movement; the defaults are only starting points.

## Evaluation plan
Record consented test clips with varied lighting, camera positions, and body types. Compare automatic counts against manually annotated repetitions. Report count MAE, count error rate, and landmark visibility rate. Do not call these metrics clinical accuracy.


## Public research dataset integration

The repository includes a metadata-only inspection step for [REHAB26-ViewAngles](https://zenodo.org/records/23018128). The dataset provides 1,665 annotated repetitions across arm abduction, squats, and shoulder extension, with 2D/3D MediaPipe skeleton sequences, correctness labels, error types, and camera/viewpoint variation. The automated workflow currently downloads only the small `Segmentation.csv` annotation file to verify its actual schema; it does not download or redistribute the 9.1 GB video archive or the 686 MB joint-sequence archive.

**Dataset licence:** academic/non-profit and non-commercial research use only (CC BY-NC 4.0). Cite Jánošová et al. (2026), *Impact of Patient Orientation in Single- and Multi-View Camera Environments for AI-based Rehabilitation Monitoring*, https://doi.org/10.48550/arXiv.2609.35726. The dataset contains only five participants, so subject-independent evaluation and careful limitation statements are essential.

The benchmark is not yet complete. After validating the annotation schema and joint-sequence alignment, the next evaluation will report repetition-count error and exercise-correctness classification metrics, split by participant to reduce identity leakage. These measures are not interchangeable with generic accuracy or clinical effectiveness.
