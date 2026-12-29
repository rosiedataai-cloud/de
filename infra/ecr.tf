# ───────────────────────────
# 저장소 구성
# ───────────────────────────
resource "aws_ecr_repository" "generator" {
  name                 = local.repository_name
  image_tag_mutability = "MUTABLE" # 같은 태그로 이미지 갱신 허용
  force_delete         = true
  # 이미지 푸시시 자동 검사
  image_scanning_configuration {
    scan_on_push = true
  }
  tags = {
    Name = "${var.project_name}-ecr-loggen-repo"
  }
}

# ───────────────────────────
# ECR 저장에 관련된 생애주기 정책 -> 저장소에 정책 부여
# ───────────────────────────
resource "aws_ecr_lifecycle_policy" "generator" {
  # 정책에 영향을 받을 저장소 지정
  repository = aws_ecr_repository.generator.name
  # 정책 구성 => HCL 작성 => json 변환 처리
  policy = jsonencode({
    rules = [
      {
        # lifecycle 규칙 실행 우선순위
        rulePriority = 1
        # 설명
        description = "최신 이미지 10개만 유지"
        # 선택
        selection = {
          # 태그 존재여부 상관없다. 모든 이미지 대상
          tagStatus = "any"
          # 기준
          countNumber = 10
          # 저장된 이미지 개수가 기준을 초과하면 오래된 이미지를 제외->최신순
          countType = "imageCountMoreThan"
        }
        # 액선
        action = {
          # 오래된 이미지 만료시켜서 삭제
          type = "expire"
        }
      }
    ]
  })
}