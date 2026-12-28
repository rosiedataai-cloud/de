"""
목표 : s3 객체 감시(센서), 데이터 읽기, 처리등 삭제등
응용 : 렌터카 사진 촬영 후 반납 -> 센서 -> 읽기 -> AI 평가 -> 응답 후 -> 삭제/이관
task : 하이브리드 스타일
"""

# 1. 모듈가져오기
from datetime import timedelta
import pendulum
from airflow.sdk import dag, task
# s3 관련 라이브러리 체크 
from airflow.providers.amazon.aws.transfers.local_to_s3 import LocalFilesystemToS3Operator
from airflow.providers.amazon.aws.hooks.s3 import S3Hook
# dags 하위에 존재하는 모든 dags 폴더 하위로 위치 -> 모듈 가져오기는 dags부터 위치를 설정하면 됨
from common import AWS_CONN_ID, BUCKET_NAME

# 2. 전역변수
KST = pendulum.timezone("Asia/Seoul") # 한국 표준시
# aws 관련 상수 정의
UPLOAD_FILE_NAME = "sensor_data.csv"  # 수정, 업로드 파일명
LOCAL_PATH  = f"/opt/airflow/dags/data/{UPLOAD_FILE_NAME}" # 컨테이너 내부 파일 실경로

# 3. DAG 정의
@dag(
     dag_id         = "09_aws_producer",                # 수정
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
     tags           = ["s3", "aws", "producer"] # 수정
)
def aws_s3_producer():
    # 3-1. TASK 선언 및 생성
        
    # 3-2. 의존성
    pass

# 4. DAG 객체 생성
aws_s3_producer()