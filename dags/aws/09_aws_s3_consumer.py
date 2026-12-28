"""
목표 : csv 동적 생성(데이터) 후 s3 업로드
task : 하이브리드 스타일
"""
# 기본 틀 작업 진행

# 1. 모듈가져오기
from datetime import timedelta
import pendulum
from airflow.sdk import dag, task
# s3 관련 라이브러리 체크 
from airflow.providers.amazon.aws.hooks.s3 import S3Hook
from airflow.providers.amazon.aws.sensors.s3 import S3KeySensor # 특정 s3내 저장된 객체를 감시
from airflow.providers.amazon.aws.operators.s3 import S3DeleteObjectsOperator #s3내 특정 객체 삭제

from common import AWS_CONN_ID, BUCKET_NAME

# 2. 전역변수
KST = pendulum.timezone("Asia/Seoul") # 한국 표준시
# aws 관련 상수 정의
UPLOAD_FILE_NAME = "sensor_data.csv"  # 수정, 업로드 파일명
# 프로듀서가 업로드한 객체키 경로 정의 필요


# 3. DAG 정의
@dag(
     dag_id         = "09_aws_s3_consumer",                # 수정
     description    = "csv 동적 생성(데이터) 후 s3 업로드",  # 수정
     default_args   = {
        "owner"             : "ai-cp2-11",
        "depends_on_past"   : False,      
        "retries"           : 1,          
        "retry_delay"       : timedelta(minutes=1),
     },
     schedule       = "@daily",
     start_date     = pendulum.datetime(2026, 12, 20, tz=KST),
     catchup        = False,
     tags           = ["s3", "aws", "consumer"] # 수정
)
def aws_s3_consumer():
    # 3-1. TASK 선언 및 생성
    # 센서 오퍼레이터 구성 -> 센싱 작업 진행
    wait_for_trigger = S3KeySensor(
        task_id      = "wait_for_trigger",
        bucket_key   = "S3_key",
        bucket_name  = "BUCKET_NAME",
        aws_conn_id  = AWS_CONN_ID,
        # 센싱에 대한 인터벌 등 세팅
        mode            = "reschedule",     # 확인 간격 동안 스케줄 재할당
        poke_interval   = 10,               # 10초 간격 객체 확인
        timeout         = 60*10,            # 최장 대기 10분
    )
    # 센서에 잡힌 객체 읽기
    @task
    def extract_data():
        # 실제 업로드 되었는지 체크
        hook = S3Hook(aws_conn_id=AWS_CONN_ID) # s3 연결 객체 생성
        # 체크 (실제 존재하는가?)
        data = hook.read_key(key=S3_key, bucket_name=BUCKET_NAME)
        # 성공
        print(data)
        pass

     # 해당 객체 삭제 -> 최초 상태를 유지 -> 센서 작동 준비
    delete_data = S3DeleteObjectsOperator(
        task_id = "delete_data",
        keys    = [S3_KEY],
        bucket  = BUCKET_NAME,
        aws_conn_id = AWS_CONN_ID,
    )
        
    # 3-2. 의존성
    # 감지 > 읽기(및 처리) > 삭제
    wait_for_trigger >> extract_data() >> delete_data 
    
# 4. DAG 객체 생성
aws_s3_consumer()
