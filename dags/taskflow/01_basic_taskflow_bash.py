'''
airflow 3.x task flow 중심 코드
'''
# 1. 모듈 가져오기
# 시간 간격표현, 차이계산 등
from datetime import timedelta
import pendulum
# 3.x 기준 dag, task를 sdk를 통해서 획득 (경로)
from airflow.sdk import dag
# bash 실행 전용. 명령 bash command로 지정
from airflow.sdk import BashOperator

# 필요시 외부에서 구성하는 변수값들(복잡해서 외부로 뺐다)
default_args = {
    "owner"             : "ai-cp2-11",          
    "depends_on_past"   : False,                
    "retries"           : 1,                    
    "retry_delay"       : timedelta(minutes=5),
}

# 2. dag 정의
@dag(
     dag_id         = "01_basic_taskflow_bash", 
     description    = "task flow 기반 구성",            
     default_args   = default_args,
     schedule       = "@daily",         
     start_date     = pendulum.datetime(2026, 12, 20, tz="Asia/Seoul"),  
     catchup        = False,            
     tags           = ["bash", "taskflow"]
     )
def basic_bash():
    # 2-1. TASK 정의 - taskflow 사용
    # 2-1-1. 시간 출력 task
    t1 =
    # 2-1-2. 5초간 잠시 대기 task
    t2 = 
    # 2-1-3. 메세지 출력 task
    t3 =
    # 2-2. task 생성
    t1 = date_print()
    t2 = sleep()
    t3 = echo_print()

    # 2-3. 의존성 부여, task 실행 순서 정의
    t1 >> t2 >> t3
    pass

# 3. DAG 객체 생성 - @dag가 연결된 함수를 호출함으로써
bash_dag = basic_bash()