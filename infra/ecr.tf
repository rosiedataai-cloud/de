# ───────────────────────────
# 저장소 구성
# ───────────────────────────
resource "aws_ecr_repository" "generator" {
  name = local.repository_name
  image_tag_mutability = "MUTABLE" # 같은 태그로 이미지 갱신 허용
  force_delete = true 
  # 이미지 푸시시 자동 검사
  image_scanning_configuration {
    scan_on_push = true
  }
  tags = {
    Name = "${var.project_name}-ecr-loggen-repo"
  }
}