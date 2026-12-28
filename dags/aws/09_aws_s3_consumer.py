"""
목표 : s3 객체 감시(센서), 데이터 읽기, 처리등 삭제등
응용 : 렌터카 사진 촬영후 반납 -> 센서 -> 읽기 -> AI 평가 -> 응답 후 -> 삭제/이관
task : 하이브리드 스타일
"""
# 1. 모듈가져오기
from datetime import timedelta
import pendulum
from airflow.sdk import dag, task
# s3 관련 라이브러리 체크
from airflow.providers.amazon.aws.hooks.s3 import S3Hook
from airflow.providers.amazon.aws.sensors.s3 import S3KeySensor                 # 특정 s3내 저장된 객체를 감시
from airflow.providers.amazon.aws.operators.s3 import S3DeleteObjectsOperator   # s3내 특정 객체 삭제

from common import AWS_CONN_ID, BUCKET_NAME

# 2. 전역변수
KST = pendulum.timezone("Asia/Seoul") # 한국 표준시
# aws 관련 상수 정의
UPLOAD_FILE_NAME = "sensor_data.csv"  # 업로드 파일명
# 프로듀서가 업로드한 객체키 경로 정의
S3_KEY = UPLOAD_FILE_NAME             # 추후 경로가 추가될 것을 고려하여 별도 변수로 관리

# 3. DAG 정의
@dag(
     dag_id         = "09_aws_s3_consumer",
     description    = "s3 객체 감시 후 읽기, 삭제",
     default_args   = {
        "owner"             : "ai-cp2-11",
        "depends_on_past"   : False,
        "retries"           : 1,
        "retry_delay"       : timedelta(minutes=1),
     },
     schedule       = "@daily",
     start_date     = pendulum.datetime(2026, 12, 20, tz=KST),
     catchup        = False,
     tags           = ["s3", "aws", "consumer"]
)
def aws_s3_consumer():
    # 3-1. task 선언 및 생성
    # 센서 오퍼레이터 구성 -> 센싱 작업 진행
    wait_for_trigger = S3KeySensor(
        task_id     = "wait_for_trigger",
        bucket_key  = S3_KEY,
        bucket_name = BUCKET_NAME,
        aws_conn_id = AWS_CONN_ID,
        # 센싱에 대한 인터벌등 세팅
        mode          = "reschedule",   # 확인 간격 동안 스케줄 재할당
        poke_interval = 10,             # 10초 간격 객체 확인
        timeout       = 60 * 10,        # 최장 대기 10분
    )

    # 센서에 잡힌 객체 읽기
    @task
    def extract_data():
        hook = S3Hook(aws_conn_id=AWS_CONN_ID)                          # s3 연결 객체 생성
        data = hook.read_key(key=S3_KEY, bucket_name=BUCKET_NAME)       # 객체 내용 읽기
        print(data)

    # 해당 객체 삭제 -> 최초 상태를 유지 -> 센서 작동 준비
    delete_data = S3DeleteObjectsOperator(
        task_id     = "delete_data",
        bucket      = BUCKET_NAME,
        keys        = [S3_KEY],
        aws_conn_id = AWS_CONN_ID,
    )

    # 3-2. 의존성 : 감지 > 읽기(및 처리) > 삭제
    wait_for_trigger >> extract_data() >> delete_data

# 4. DAG 객체 생성
aws_s3_consumer()