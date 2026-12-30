# [실버 추가] flink 리소스 구성
# 여기서만 쓸거면 여기서 만들어두 돼 locals
locals {
  # flink 앱 로컬 경로
  # ${path.module} : ~/infra
  flink_artifact_path = "${path.module}/../flink/target/flink-silver.zip"
}

# flink app -> s3에 위치
resource "aws_s3_object" "flink_app" {
  
}

# flink
resource "aws_kinesisanalyticsv2_application" "silver" {
  
}