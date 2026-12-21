'''
- 조건 분기, Trigger rule
- task가 일직선으로 진행 => 분기할 수 있다
'''
# 1. 모듈 가져오기 
from datetime import timedelta
import pendulum
from airflow.sdk import dag, task, TriggerRule  # 트리거룰 : 조건이 있다
# 실제로는 업무를 하지 않는 오퍼레이터. 시작, 분기, 합류, 그래프 구조등 표현시 사용
from airflow.providers.standard.operators.empty import EmptyOperator

# 2. 전역변수
KST = pendulum.timezone("Asia/Seoul")     # 한국 표준시

# 3. DAG 정의
def basic_branching():
    # 3-1. TASK 정의 -> 수행 순서대로 정의할 필요 X
    @task.branch(task_id="branch")
    def choice_branch():
       pass

    @task(task_id="process")
    def run_process():
       pass        

    # 3-2. TASK 생성 (하이브리드 방식, taskflow + operator)
    start    = EmptyOperator(task_id="start")
    skip     = EmptyOperator(task_id="skip")
    end      = EmptyOperator(task_id="end")
    branch   = choice_branch()
    process  = run_process()
    # 3-3. TASK 의존성(수행순서)
    start >> branch 
    # branch에서는 process 혹은 skip으로 전개, 무조건 이후 end로감 
    branch >> [process, skip] >> end

    pass



# 4. DAG 생성
basic_context_jinja_macro()