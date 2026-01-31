from fastapi import FastAPI
import boto3
import os
from magnum import Magnum

app = FastAPI()
emr = boto3.client("emr-serverless")

@app.get("/trigger-etl")
def lambda_handler():
    emr.start_job_run(
        applicationID = os.environ["APP_ID"],
        executionRoleARN = os.environ["ROLE"],
        jobDriver = {"sparkSubmit": {"entryPoint": os.environ["SCRIPT"]}}
    )

    return {"status": "Manual Triggered ETL"}