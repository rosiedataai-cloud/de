'''
- 목표 : 신용(레벨)평가 -> 고객데이터(하루동안 쌓인)를 00시에 돌려서 -> 고객 등급을 갱신(업데이트) : 배치성
#        L 데이터 전송 -> 서버평가(패턴|공식|AI평가-> 응답하는 구조)
'''
# 1. 모듈 가져오기
from datetime import timedelta
import pendulum
from airflow.sdk import dag, task, get_current_context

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
    tags           = ["multi-dag", "etl"] # 수정
)
def api_server_used():
    pass

