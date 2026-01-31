# Serverless Event-Driven ETL Pipeline on AWS (Terraform + FastAPI + EMR Serverless)

---

## Project Overview

This project demonstrates a production-grade serverless ETL pipeline
built using AWS and Infrastructure as Code (Terraform). The system
supports both automatic event-driven processing and manual API-based
triggering, enabling flexible, scalable, and cost-efficient data
processing workflows.

The pipeline processes raw data uploaded to Amazon S3 using PySpark on
EMR Serverless and stores the transformed data back into S3 or Amazon
Redshift. The workflow can be triggered automatically via S3 events or
manually through REST APIs built using FastAPI.

---

## Key Features

- Fully serverless architecture\
- Dual trigger system (Automatic + Manual)\
- Infrastructure as Code using Terraform\
- PySpark ETL processing using EMR Serverless\
- FastAPI microservice deployed on AWS Lambda\
- Event-driven data processing\
- Scalable and cost-efficient workflow\
- Production-ready cloud design

---

## Architecture Diagram

### High-Level Architecture

```mermaid
flowchart LR

A[User Uploads File] --> B[S3 Bucket]
B --> C[Lambda - S3 Trigger]
C --> D[EMR Serverless - PySpark ETL]
D --> E[Processed Data - S3 / Redshift]

F[Client / Dashboard] --> G[API Gateway]
G --> H[Lambda - FastAPI]
H --> D
```

---

## Technologies Used

### Cloud Services

- AWS S3
- AWS Lambda
- AWS EMR Serverless
- AWS API Gateway
- Amazon Redshift (Optional)
- AWS IAM
- AWS CloudWatch

### Programming & Frameworks

- Python
- FastAPI
- PySpark
- Mangum

### DevOps & IaC

- Terraform
- AWS CLI

---

## Project Structure

    serverless-etl-project/
    ├── terraform/
    ├── lambda_s3_trigger/
    ├── lambda_fastapi/
    ├── pyspark/
    └── README.md

---

## Workflow Explanation

### Automatic Event-Driven ETL

1. Upload file to S3 input folder\
2. S3 triggers Lambda\
3. Lambda starts EMR Serverless job\
4. PySpark processes data\
5. Output stored in S3 or Redshift

### Manual API-Driven ETL

1. Client sends API request\
2. API Gateway invokes FastAPI Lambda\
3. FastAPI triggers EMR ETL job\
4. Processed data stored in output storage

---

## Deployment Guide

### Prerequisites

- Terraform
- AWS CLI
- Python 3.10+

### Configure AWS CLI

    aws configure

### Deploy Infrastructure

    terraform init
    terraform plan
    terraform apply

---

## Testing

### Automatic Trigger

Upload file to:

    s3://`<bucket-name>`/input/sample.csv

### Manual Trigger

    GET https://`<api-endpoint>`/trigger-etl

---

## Monitoring

- AWS CloudWatch for logs and metrics
- EMR job status tracking

---

## Future Enhancements

- CI/CD integration
- Authentication via AWS Cognito
- Job status tracking API
- Data validation checks

---

## 👨‍💻 Author

N Muhammed Nishan

GitHub: https://github.com/nishankode

LinkedIn: https://linkedin.com/in/muhammednishan

---

⭐ If you like this project, consider giving it a star!
