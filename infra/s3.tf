# [브론즈 추가] 데이터 레이크 역할, 브론즈, 실버, 골드 데이터를 저장하는 스토리지 -> 인프라를 다 삭제해도 놔둬야하는 것 중 하나
resource "aws_s3_bucket" "data" {
  # 버킷명 (하위 경로로 브론즈, 실버, 골드 데이터 관리)
  bucket = "${var.project_name}-s3-bk-${data.aws_caller_identity.current.account_id}" # account_id:계정 누르면 나오는 8자리 숫자
  # 버킷 삭제시 내부데이터도 같이 삭제되게 할 것인가?
  # 현재 실습 true, 프로젝트 구성시 false => 상황에 맞게 조절
  force_destroy = true # 생애주기와 맞게
}
# 외부 public 접근 차단 (내부에서만 접근 가능, 권한이 있는 경우에만 접근 가능)
resource "aws_s3_bucket_public_access_block" "data" {
  # 버킷
  bucket = aws_s3_bucket.data.id
  # 정책
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}
