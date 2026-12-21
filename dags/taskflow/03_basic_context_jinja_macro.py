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
     tags           = ["jinja", "macro", "context"] # 수정
)
def basic_context_jinja_macro():
    # 3-1. TASK 정의
    # jinja : flask|django|fastapi의 템플릿엔진, LLM프롬프트 {% 수행문 %}, {{ 값 }}
    @task.bash(task_id="jinja_used_task")
    def jinja_used():
        # context의 성질을 특정값을 추출하기 위한 키값 그대로 사용
        # 활성화 : DAG를 ON 시키는 상황에서 자동실행된 결과물 -> ds 오차 있음
        # 트리거 실행 : ds의 실제 실행(수행)시간으로 반영
        # {{ <context의 특정값을 추출하기 위한 키>}} => 바로 출력됨
        return (
            "echo '기준일 {{ ds }}';"
            "echo 'TASK ID {{ ti.task_id }}'"
        )    
    @task.bash(task_id="macro_used_task")
        def macro_used():
            return (
                "echo '일주일 전 날짜 {{ macros.ds_add( ds, -7) }}';"
                "echo '난수 {{ macros.random() }}'" # jinja 템플릿 + macros. 함수 활용
            )

    # 3-2. TASK 생성
    t1 = jinja_used()
    t2 = macro_used()
    #t3 =
    # 3-3. TASK 의존성(수행순서)
    # TASK가 1개이면 의존성 표시 X
    t1 >> t2 #>> t3
    pass

# 4. DAG 생성
basic_context_jinja_macro()