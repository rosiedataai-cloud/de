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
import random

# 2. 전역변수
KST = pendulum.timezone("Asia/Seoul")     # 한국 표준시

# 3. DAG 정의
def basic_branching():
    # 3-1. TASK 정의 -> 수행 순서대로 정의할 필요 X
    @task.branch(task_id="branch")
    def choice_branch():
       # 선택 => 조건은 랜덤으로 구성 => 선택은 해당 task가 실행될 때 처리됨
       # task_id 값을 선택
       # random.choice() 임의로 구성, 실제라면 비지니스 로직에 의해 분기
       selected = random.choice(["process","skip"])
       print(f"선택 분기 task id 값 : {selected}")
       return selected
       
    @task(task_id="process")
    def run_process():
       # 단순 출력
       print("process tast 수행")
               

    # 3-2. TASK 생성 (하이브리드 방식, taskflow + operator)
    start    = EmptyOperator(task_id="start")
    skip     = EmptyOperator(task_id="skip")
    end      = EmptyOperator(
       task_id="end",
       # 상위 task 중에서 실패는 없고, 최소 하나 성공이면 실행됨
       trigger_rule = TriggerRule.NONE_FAILED_MIN_ONE_SUCCESS)
    branch   = choice_branch()
    process  = run_process()

    # 3-3. TASK 의존성(수행순서)
    start >> branch 
    # branch에서는 process 혹은 skip으로 전개, 무조건 이후 end로감 
    branch >> [process, skip] >> end

   
# 4. DAG 생성
basic_context_jinja_macro()