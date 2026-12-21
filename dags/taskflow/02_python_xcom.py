'''
Python 작업(task), XCom을 통한 task간 데이터 공유/전달, Context 이해
XCom은 ti에 의해 작성(반환값)될수 있고, 다른 task에서 참조하여 데이터를 획득할수 있다 => task간 데이터 전달
이런 공간을 총관 관리하는 곳이 Context라고 한다. Airflow은 task 실행에 대한 전체 관리 공간 Context 제공함
'''
# 1. 모듈 가져오기
from datetime import timedelta
import pendulum
# get_current_context 함수는 task 실행시 context 정보를 획득하는 함수
from airflow.sdk import dag, task, get_current_context

default_args = {
    "owner"             : "ai-cp2-11",
    "depends_on_past"   : False,      
    "retries"           : 1,          
    "retry_delay"       : timedelta(minutes=5),
}

# 2. dag 정의
@dag(
     dag_id         = "02_python_xcom",         # 수정
     description    = "python 수행, xcom 사용",  # 수정
     default_args   = default_args,
     schedule       = "@daily",
     start_date     = pendulum.datetime(2026, 12, 20, tz="Asia/Seoul"),
     catchup        = False,
     tags           = ["python", "xcom", "context"] # 수정
)
def basic_bash():
    # 2-1. TASK 정의 - taskflow 사용 
    @task(task_id="extract_task")   
    def _extract():
        # Context = get_current_context() # ti의 내부정보, 메타 정보 접근 가능
        # @task로 정의된 함수에서 반환 => xcom 공간(스토리지)에 기록됨
        return "추출한 데이터를 xcom에 게시"
    
    @task(task_id="transform_task")
    def _transform( data ):
        # xcom의 게시된 정보는 특정 ti의 반환값을 직접 넣거나, 참조하여 획득하거나
        # 로그 => print
        print(f"transform : { data }")

    # 2-2. task 생성 + 의존성
    data = _extract()
    _transform( data ) # _extract() ti가  xcom에 게시된 내용을 _transform() ti에게 전달하겠다
    pass

# 3. @dag가 연결된 함수를 호출함으로써 DAG 객체 생성
bash_dag = basic_bash()