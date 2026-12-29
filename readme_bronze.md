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