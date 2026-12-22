'''
- 목표 : 신용(레벨)평가 -> 고객데이터(하루동안 쌓인)를 00시에 돌려서 -> 고객 등급을 갱신(업데이트) : 배치성
#        L 데이터 전송 -> 서버평가(패턴|공식|AI평가-> 응답하는 구조)
'''
# 1. 모듈 가져오기
from datetime import timedelta
import pendulum
from airflow.sdk import dag, task, get_current_context
from common.api import * 

# 2. 전역변수
KST = pendulum.timezone("Asia/Seoul") # 한국 표준시

# 3. DAG 정의
@dag(
    dag_id         = "07_api_server_used",                                          # 수정
    description    = "합성 고객 데이터 활용, fastapi 연계, 신용(레벨)평가 업데이트",   # 수정
    default_args   = {
        "owner"             : "ai-cp2-11",
        "depends_on_past"   : False,      
        "retries"           : 1,          
        "retry_delay"       : timedelta(minutes=1),
    },
    schedule       = "@daily",
    start_date     = pendulum.datetime(2026, 12, 20, tz=KST),
    catchup        = False,
    tags           = ["api", "etl"] # 수정
)
def api_server_used():
    # 1. 고객 테이블 생성, 더미 데이터(기초 합성 데이터) 삽입
    @task(task_id = "init_table_insert_user_task")
    def init_table_insert_user_task():
        init()
        pass
    # 2. 조건에 해당되는 고객 데이터 획득
    @task(task_id = "extract_user_task")
    def extract_user_task():
        return extract()
        pass
    # 3. 데이터를 고객 평가 api(서버)를 이용하여 전송 -> 결과 -> xcom 저장(임시)
    @task(task_id = "transform_user_task")
    def transform_user_task( users ):
        return transform ( users )
        pass
    # 4. 해당 내용을 고객 테이블에 업데이트 -> 고객 신용평가 점수 신규 적용/업데이트 반영
    @task(task_id = "load_user_task")
    def load_user_task( results ):
        load( results ) 
        pass

    # 5. task 생성
    creatd = init_table_insert_user_task() 
    users = extract_user_task()
    results = transform_user_task( users )
    load_user_task( results ) 

    # 6. 의존성, xcom을 사용하는 특성 활용
    creatd >> users

# 7.
api_server_used()


