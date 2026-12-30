provider "aws" {
  region = var.aws_region
  default_tags {
    tags = {
      Project  = var.project_name
      ManageBy = "Terraform"
    }
  }
}
# 가용영역 조회
data "aws_availability_zones" "available" {
  state = "available"
}
# [브론즈 추가] AWS Account ID 조회 -> S3 버킷 이름에 활용
data "aws_caller_identity" "current" {}

provider "aws" {
  region = var.aws_region
  alias  = "flink_no_tags"
}