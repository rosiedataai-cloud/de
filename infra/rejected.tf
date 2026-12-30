# [실버 추가] 리젝 데이터 처리 구성을 위한 kinesis, firehose 통합 구성
resource "aws_kinesis_stream" "rejected" {
  name = local.rejected_kinesis_stream_name
  stream_mode_details {
    stream_mode = "PROVISIONED"
  }
  shard_count      = var.rejected_kinesis_shard_count
  retention_period = var.rejected_kinesis_retention_hour
}

# 실버레이어 단계에서 정상 데이터가 흘러가는 kinesis에 연동되는 firehose 구성 
resource "aws_kinesis_firehose_delivery_stream" "rejected" {
  destination = "extended_s3"
  name        = local.rejected_firehose_name
  kinesis_source_configuration {
    kinesis_stream_arn = aws_kinesis_stream.rejected.arn
    role_arn           = aws_iam_role.rejected_firehose_role.arn
  }
  extended_s3_configuration {
    bucket_arn          = aws_s3_bucket.data.arn
    role_arn            = aws_iam_role.rejected_firehose_role.arn
    buffering_size      = var.firehose_buffer_size
    buffering_interval  = var.firehose_buffer_interval
    compression_format  = "GZIP" # 압축
    custom_time_zone    = "Asia/Seoul"
    prefix              = "rejected/year=!{timestamp:yyyy}/month=!{timestamp:MM}/day=!{timestamp:dd}/hour=!{timestamp:HH}/"
    error_output_prefix = "error/rejected/!{firehose:error-output-type}/year=!{timestamp:yyyy}/month=!{timestamp:MM}/day=!{timestamp:dd}/hour=!{timestamp:HH}/"
  }
  depends_on = [
    aws_iam_role_policy.firehose_rejected
  ]
}