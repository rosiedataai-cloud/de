'''
- Jinja 템플릿 활용, macro 사용, context 활용
'''
# 1. 모듈 가져오기 (02파일 복붙)
from datetime import timedelta
import pendulum
from airflow.sdk import dag, task, get_current_context

# 2. 전역변수
KST = pendulum.timezone("Asia/Seoul")     # 한국표준시

# 3. DAG 정의
@dag(
     dag_id         = "03_context_jinja_macro",  # 수정
     description    = "context,jinja,macro 사용",   # 수정
     default_args   =  {
        "owner"             : "ai-cp2-11",
        "depends_on_past"   : False,      
        "retries"           : 1,          
        "retry_delay"       : timedelta(minutes=1),
    },
     schedule       = "@once",
     start_date     = pendulum.datetime(2026, 12, 20, tz=KST),
     catchup        = False,
     tags           = ["jinja", "micro", "context"] # 수정
)
    # 3-1. TASK 정의
    # 3-2. TASK 생성
    # 3-3. TASK 의존성(수행순서)

# 4. DAG 생성