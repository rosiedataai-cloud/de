# 개요
- log_gen 브런치는 로그를 cloudwatch에 저장하고 있음
    - 모니터링 용도임, 데이터 파이프라인 관점에서는 불필요한 경로임
- s3에 다이렉트로 저장한다면
    - 불필요한 I/O가 아주 많이 발생(건건이 발생 -> 비용 크게 상승)
    - 작은 파일들이 많이 발생
    - 부적절함
- 실시간 스트리밍 수집 서비스 활용 -> kinesis 활용
- 데이터를 모아서(시간 기준, 용량 기준) 한번에 s3로 저장 -> firehose 활용
- Streaming Ingestion 
- 발전 방향
    - [v]현재 : loggen -> kinesis -> firehose(버퍼링/포맷팅(jsonl|parquet|ice..)) -> s3    
    - 발전 : loggen -> kinesis -> flink(대용량 실시간 전처리) or labmda -> kinesis -> firehose -> s3  

# 목표시스템
- 메달리온 아키텍처 기반에서 데이터 파이프라인을 구성하여 브론즈 레이어까지 구성
```
                                    ┌→ CloudWatch Logs
                                    │   운영/디버깅
`Fargate(ECS task) log generator` ──┤
                                    │
                                    └→ Kinesis
                                        │
                                        │
                                        ↓
                                        Firehose
                                        ↓
                                        S3 : bronze layer (메달리온 아킥텍처 기반)
                                      
```

# 메달리온 아키텍처 (Medallion Architecture)
- 데이터 레이크하우스에서 데이터를 브론즈(Bronze) → 실버(Silver) → 골드(Gold) 세 계층으로 나누어 품질과 구조를 `점진적으로 끌어올리는 데이터 설계 패턴`
- 3계층
    - 브론즈(Bronze, 원시 데이터) :
        - 수집한 원본 거의 변형없이 그대로
        - 오염데이터는 별도 관리
    - 실버(Silver, 정제·표준화 데이터) :
        - 중복 제거, 결측치·이상치 처리, 스키마 검증, 시간대/형식 표준화, 소스 간 조인을 거쳐 전사 기준의 '단일 진실 공급원(Single Source of Truth)'
        - pandas/polas/spark 등 데이터 처리 모듈 필요
        - 처리 시간 및 빈도에 따라 airflow 가동
        - athean, openserch, pandas/polas/spark => lamdba, spark(emr)등 서비스 활용
    - 골드(Gold, 비지니스 최적화 데이터) : 
        - 모델 학습용, 데이터 분석용, 대시보드(관제)용, 보고서 기반(의사결정을 위한)등 ...
        - athena, openserch, pandas/polas/spark => lamdba, spark(emr)등 서비스 활용

# 인프라 구성 (업데이트)
```
- 기존 => 관련된 인프라 요소 수정
    - variables.tf  : 리전, 프로젝트명, ..
    - version.tf    : 버전
    - provider.tf   : 공급자 (aws)
    - locals.tf     : 반복 데이터, 가공값
    - vpc.tf        : 네트워크    
    - sg.tf         : 보안 그룹
    - iam.tf        : 실행환경 fargate가 ecr에서 이미지 획득, cloudwatch에 로그 기록 -> 권한 부여    
    - logs.tf       : cloudwatch에 로그 그룹을 생성하여 저장(추후 데이터 파이프라인 구성시 제외) -> 모니터링
    - ecr.tf        : 로그 생성기를 가진 이미지(도커로 생성) 저장하는 저장소
    - ecs.tf        : elastic container service. 클러스터를 구성. 이미지를 가져와서 컨테이너가 구동되는 실행 환경(=fargate) 제공 
                      -> 1회성(서버리스, 상시 운영 x -> 비용 저렴) 완전 관리형 컨테이너    
    - output.tf     : 각종 정보 출력
- 추가
    - kinesis.tf
    - firehose.tf
    - s3.tf
```