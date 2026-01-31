import boto3
import os

emr = boto3.client("emr-serverless")

def lambda_handler(event, context):
    emr.start_job_run(
        applicationID = os.environ["APP_ID"],
        executionRoleARN = os.environ["ROLE"],
        jobDriver = {"sparkSubmit": {"entryPoint": os.environ["SCRIPT"]}}
    )

    return {"status": "S3 Triggered ETL"}