# 1. 모듈 가져오기
from datetime import timedelta
import pendulum
from airflow.sdk import dag, task, get_current_context

# 2. 전역변수
KST = pendulum.timezone("Asia/Seoul") # 한국 표준시

# 3. DAG 정의
@dag(
     dag_id         = "06_multi_dag_2_transform", # 수정
     description    = "mysql 대상으로한 ETL",  # 수정
     default_args   = {
        "owner"             : "ai-cp2-11",
        "depends_on_past"   : False,      
        "retries"           : 1,          
        "retry_delay"       : timedelta(minutes=1),
     },
     schedule       = "@once",
     start_date     = pendulum.datetime(2026, 12, 20, tz=KST),
     catchup        = False,
     tags           = ["mysql", "etl"] # 수정
)
def multi_dag_2_transform():
    # 3-1. transform 후 csv 저장 후 저장 경로 xcom 등록
    
    # 3-2. TriggerDagRunOperator를 이용하여 다음 DAG 가동 
    pass

# 4. DAG 생성
multi_dag_2_transform()