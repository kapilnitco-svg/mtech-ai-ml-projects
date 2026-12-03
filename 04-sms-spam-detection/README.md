# SMS Spam Detection with Serverless Cloud Deployment Blueprint

A classical machine-learning pipeline that classifies SMS text as spam or ham using TF-IDF and Logistic Regression. Includes an AWS SAM blueprint for an API Gateway endpoint protected with AWS IAM authorization.

## Dataset
The download helper retrieves the UCI SMS Spam Collection. Review the dataset's terms and cite the source in academic submissions.
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/download_data.py
python src/train.py
python src/predict.py --text "Congratulations, you have won a prize"
```

## Evaluation
The training script creates a stratified train/test split and reports accuracy, spam precision, spam recall, spam F1, macro F1, and a confusion matrix. Spam recall is important because false negatives allow spam through; precision matters because false positives can hide legitimate messages. Review both error types.

The resume's 94% figure is not treated as verified. Only report measured results from the downloaded dataset and held-out test set, and describe the dataset/split.

## AWS deployment blueprint
The SAM template deploys a Lambda function behind API Gateway with AWS_IAM authorization. Build in an AWS SAM environment compatible with the configured Python runtime:
```bash
sam build --use-container
sam deploy --guided
```
The trained `artifacts/spam_pipeline.joblib` must be included in the Lambda deployment package. The template uses IAM authorization; clients need signed AWS requests and appropriate execute-api permissions. Do not expose an unauthenticated public endpoint for this demo.


## Verified benchmark result (GitHub Actions, 2026-12-03)

The automated run parsed 5,574 records, removed 414 exact duplicates, and evaluated 5,160 unique messages using a stratified train/validation/test split (4,128 / 826 / 1,032). The decision threshold (0.42) was selected on the validation split only; the final metrics below are from the untouched test split.

| Metric | Test result |
|---|---:|
| Accuracy | 97.58% |
| Spam precision | 86.52% |
| Spam recall | 95.31% |
| Spam F1 | 90.71% |
| Macro F1 | 94.66% |

Accuracy and macro F1 exceed 94%, but spam precision and spam F1 do not. This trade-off means some legitimate messages are incorrectly flagged as spam; inspect the confusion matrix before deployment. The model artifact and confusion matrix are available in the [GitHub Actions evaluation artifact](https://github.com/kapilnitco-svg/mtech-ai-ml-projects/actions/runs/47188715351/artifacts/15767481047).
