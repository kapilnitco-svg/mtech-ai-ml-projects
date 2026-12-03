FROM public.ecr.aws/lambda/python:3.11

COPY requirements-lambda.txt ${LAMBDA_TASK_ROOT}/
RUN pip install --no-cache-dir -r requirements-lambda.txt

COPY lambda_function.py ${LAMBDA_TASK_ROOT}/
COPY artifacts/ ${LAMBDA_TASK_ROOT}/artifacts/

CMD ["lambda_function.lambda_handler"]
