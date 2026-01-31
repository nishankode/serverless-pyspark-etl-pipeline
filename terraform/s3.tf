resource "aws_s3_bucket" "etl_bucket" {
  bucket = "serverless-etl-pipeline-031430"
}

resource "aws_s3_object" "pyspark_script" {
  bucket = aws_s3_bucket.etl_bucket.id
  key    = "scripts/etl_script.py"
  source = "../pyspark/etl_script.py"
}
