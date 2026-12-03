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
