# [실버 추가] 리젝 데이터 처리 구성을 위한 kinesis, firehose 통합 구성
resource "aws_kinesis_stream" "rejected" {
  name = local.rejected_kinesis_stream_name
  stream_mode_details {
    stream_mode = "PROVISIONED"
  }
  shard_count = var.rejected_kinesis_shard_count
  retention_period = var.rejected_kinesis_retention_hour
}