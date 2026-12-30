variable "aws_region" {
  default     = "ap-northeast-2"
  description = "AWS내 구성된 인프라의 리전"
  type        = string
}
variable "project_name" {
  default     = "ai-cp2-11-loggen"
  description = "리소스에 적용한 프로젝트명"
  type        = string
}
variable "vpc_cidr" {
  default     = "10.20.0.0/16"
  description = "VPC CIDR, fargate 전용"
  type        = string
}
variable "public_subnet_cidrs" {
  # 대부분 리전은 AZ가 최소 2개~ 4개
  default     = ["10.20.1.0/24", "10.20.2.0/24"]
  description = "AZ 가용영역 2개로 지정"
  type        = list(string)
}
variable "log_retention_days" {
  default     = 7
  description = "로그 저장 기간. 이후 자동 삭제"
  type        = number
}
# fargate 컴퓨팅 옵션
variable "task_cpu" {
  default     = 512
  description = "0.5 vCPU"
  type        = number
}
variable "task_memory" {
  default     = 1024
  description = "Mib"
  type        = number
}
# 이미지의 태그 -> latest 최근
variable "image_tag" {
  default     = "latest"
  description = "task가 정의될 때 참고하는 태그명, 가장 최신을 의미"
  type        = string
}
# [브론즈 추가]
# 샤드 개수
variable "kinesis_shard_count" {
  default     = 1
  description = "KDS 샤드 수"
  type        = number
}
# 몇 시간까지 보관할 것이냐
variable "kinesis_retention_hour" {
  default     = 24
  description = "KDS 미전송 데이터 보관 시간"
  type        = number
}
# 버퍼 용량
# 최소 1 MiB, 최대 128 MiB입니다. 5MiB 권장
# [실버 추가] 공통으로 용량 증설
variable "firehose_buffer_size" {
  default     = 64
  description = "해당 크기만큼 데이터가 쌓이면 강제 전송, 실습상 최소로 정의"
  type        = number
}
# 최소 0 초, 최대 900 초 입니다. 300초 권장
variable "firehose_buffer_interval" {
  default     = 60
  description = "해당 시간까지 데이터가 쌓이면 강제 전송, 단 용량이 목표량에 도달하지 않았을 때 실습상 "
  type        = number
}

# [실버 추가]
# 실버용/리젝용 kinesis 샤드 수, 데이터 보관 시간
# flink 버전, 병렬처리 수, 용량, 애플리케이션 정보, 옵션
# 실버용
# 샤드 개수
variable "silver_kinesis_shard_count" {
  default     = 1
  description = "KDS 샤드 수"
  type        = number
}
# 몇 시간까지 보관할 것이냐
variable "silver_kinesis_retention_hour" {
  default     = 24
  description = "KDS 미전송 데이터 보관 시간"
  type        = number
}
# 리젝용 
# 샤드 개수
variable "rejected_kinesis_shard_count" {
  default     = 1
  description = "KDS 샤드 수"
  type        = number
}
# 몇 시간까지 보관할 것이냐
variable "rejected_kinesis_retention_hour" {
  default     = 24
  description = "KDS 미전송 데이터 보관 시간"
  type        = number
}

# flink 관련
variable "flink_runtime_environment" {
  default     = "FLINK-1_20"
  description = "flink의 런타임 환경 버전"
  type        = string
}
variable "flink_start_application" {
  default     = true
  description = "실행 옵션. 즉시 실행"
  type        = bool
}
# LATEST : flink가 가동 후 들어오는 데이터만 처리, 그 전 데이터는 처리 안 해
# TRIM_HORIZON : kinesis에 처리되지 않고 남아 있던 과거 데이터도 모두 처리 -> 백필 처리 가능 
variable "flink_source_init_position" {
  default     = "LATEST"
  description = "flink가 데이터 처리할 때 입력원 쪽에서 어디서부터 처리할 것인가"
  type        = string
}
# flink 어플리케이션 구동시 병렬 구성에 대한 수치 지정
# kinesis 샤드 1 => flink 병렬 1
variable "flink_parallelism" {
  default     = 1
  description = "병렬 세팅값"
  type        = number
}
# KPU (Kinesis Processing Unit) 하나당 paralel task 수 설정 
# KPU 컴퓨팅 과금 단위
# flink_parallelism / flink_parallelism_per_kpu = 필요한 KPU  
# kinesis 샤드 1 => flink 병렬 1, parallelism_per_kpu = 1 => 처리되는 KPU는 1
# kinesis 샤드 4 => flink 병렬 4, parallelism_per_kpu = 1 => 처리되는 KPU는 4
# kinesis 샤드 4 => flink 병렬 4, parallelism_per_kpu = 2 => 처리되는 KPU는 2  
# kinesis 샤드 4 => flink 병렬 4, parallelism_per_kpu = 1 => 처리되는 KPU는 1 

# kinesis 샤드 4 => flink 병렬 2 : flink 1개 task가 샤드 2개(여러개)  담당
# kinesis 샤드 4 => flink 병렬 4 : flink 1개 task가 샤드 1개(여러개) 담당
# kinesis 샤드 4 => flink 병렬 8 : 사용 하지 않는 상태 존재함(낭비)

variable "flink_parallelism_per_kpu" {
  default     = 1
  type        = number
  description = ""
}
