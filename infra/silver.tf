# [실버 추가] 실버 레이어 구성을 위한 kinesis, firehose 통합 구성
resource "aws_kinesis_stream" "silver" {
  name = local.silver_kinesis_stream_name
  stream_mode_details {
    stream_mode = "PROVISIONED"
  }
  shard_count = var.silver_kinesis_shard_count
  retention_period = var.silver_kinesis_retention_hour
}

# 실버레이어 단계에서 정상 데이터가 흘러가는 kinesis에 연동되는 firehose 구성 
resource "aws_kinesis_firehose_delivery_stream" "silver" {
  destination = "extended_s3"
  name = local.firehose_name
  kinesis_source_configuration {
    kinesis_stream_arn = aws_kinesis_stream.silver.arn
    role_arn = aws_iam_role.silver_firehose_role.arn
  }
  extended_s3_configuration {
    bucket_arn = aws_s3_bucket.data.arn
    role_arn = aws_iam_role.firehose_role.arn
    buffering_size     = var.firehose_buffer_size
    buffering_interval = var.firehose_buffer_interval
    compression_format = "GZIP" 
    custom_time_zone = "Asia/Seoul"
    prefix = "bronze/year=!{timestamp:yyyy}/month=!{timestamp:MM}/day=!{timestamp:dd}/hour=!{timestamp:HH}/"
    error_output_prefix = "error/!{firehose:error-output-type}/year=!{timestamp:yyyy}/month=!{timestamp:MM}/day=!{timestamp:dd}/hour=!{timestamp:HH}/"
  }
  depends_on = [
    aws_iam_role_policy.firehose
  ]
}