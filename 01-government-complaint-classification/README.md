# Government Complaint Classification and Department Routing

A reproducible NLP classification baseline that assigns a citizen complaint to a department. The pipeline uses TF-IDF features and a Linear Support Vector Classifier, then reports held-out evaluation metrics.

## Important
The 94% figure in the resume is a reported target/reference, not a verified result from this repository. Do not claim it until it is reproduced on a representative, labelled, held-out dataset. The included demo-data generator creates synthetic examples only to verify that the pipeline runs; it is not suitable for performance claims.

## Dataset format
Place a CSV at `data/complaints.csv` with these columns:
- `complaint_text`: complaint description
- `department`: correct department label

Use a lawful, de-identified dataset. Do not commit personal information or confidential citizen records.

## Run
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/make_demo_data.py
python src/train.py --data data/demo_complaints.csv --output artifacts
python src/predict.py --text "Street lights are not working in our area" --model artifacts/complaint_model.joblib
streamlit run app.py
```

For real evaluation, replace the demo CSV with your labelled dataset and run:
```bash
python src/train.py --data data/complaints.csv --output artifacts
```

## Evaluation
The training script uses a stratified held-out test split and reports accuracy, macro precision, macro recall, macro F1, a classification report, and a confusion matrix. Check class balance and inspect errors before drawing conclusions. The prediction CLI and Streamlit demo also show the SVM decision margin. This is a relative model score, **not a probability or calibrated confidence**. Empty complaint input is rejected, and the interface explicitly requires human review.


## Public benchmark dataset (added)

Run `python src/download_nyc_311.py` to retrieve up to 50,000 public NYC 311 service requests from NYC Open Data. The script prepares `data/complaints.csv` with `complaint_text` and `department` columns for the existing training script.

**Important interpretation:** this is a United States benchmark, not Indian government data. Its available text fields are the published complaint type and descriptor, and the target is the responding NYC agency. This is a useful routing benchmark but is not identical to routing raw citizen-written narratives. The dataset documentation says records contain service request details and responding agency, and do not reveal customer personally identifying information.

Run:
```bash
pip install -r requirements.txt
python src/download_nyc_311.py
python src/train.py --data data/complaints.csv
```


## Verified benchmark result (GitHub Actions, 2026-12-03)

The automated benchmark downloaded 714 cleaned labelled examples across 14 NYC agencies, then used a stratified split (535 train / 179 test). Held-out results:

| Metric | Test result |
|---|---:|
| Accuracy | 93.85% |
| Macro precision | 96.08% |
| Macro recall | 95.32% |
| Macro F1 | 95.39% |

The accuracy is below the 94% target by 0.15 percentage points; macro F1 exceeds 94%. These are results on this small US benchmark only, not Indian-government performance. The input combines published complaint type and descriptor fields, so it does not establish equivalent performance on free-form citizen narratives. The model artifact and confusion matrix are available in the [GitHub Actions evaluation artifact](https://github.com/kapilnitco-svg/mtech-ai-ml-projects/actions/runs/47188715351/artifacts/15766896462).
