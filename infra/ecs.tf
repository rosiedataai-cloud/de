# 컨테이너의 실행환경 제공 - 아마존 aws ecs
# 1. 클러스터 생성(기본 옵션으로 진행)
resource "aws_ecs_cluster" "generator" {
  name = local.cluster_name
}
# 2. Fargate에서 실행할(Fargate 실행환경) 로그 생성기 컨테이너에 대한 실행 명세서 구성
resource "aws_ecs_task_definition" "generator" {
  # task는 여러번 진행, 수정이 발생될 수도 있음 -> 이름:1, 이름:2, ... 관리 -> family
  family = local.task_family
 
  # fargate 사용 : task가 어떻게 정의된 환경(인프라)에서 사용할 것인지 지정
  requires_compatibilities = ["FARGATE"]

  # 네트워크 구성 : task가 작동할 때 2개의 존을 번갈아 가면서 사용하도록 할당
  # bridge       : Docker 브리지 네트워크 사용
  # host         : EC2 호스트 네트워크 공유
  # awsvpc       : task마다 독립적인 ENI, private IP, SG등을 할당 => 고유하게 작동
  # none         : 네트워크 사용 X
  network_mode = "awsvpc"

  # 컴퓨터 용량 지정
  cpu = tostring(var.task_cpu)
  memory = tostring(var.task_memory)
  execution_role_arn = 
  runtime_platform {
    
  }
  container_definitions = jsonencode()
}