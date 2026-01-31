resource "aws_emrserverless_application" "pyspark_app" {
  name          = "etl-pyspark-app"
  release_label = "emr-6.9.0"
  type          = "SPARK"
}
