# 1. 모듈 가져오기
from datetime import timedelta
import pendulum
from airflow.sdk import dag, task, get_current_context
from airflow.providers.standard.operators.trigger_dagrun import TriggerDagRunOperator
from common.sensor import transform_rows

# 2. 전역변수
KST = pendulum.timezone("Asia/Seoul") # 한국 표준시

# 3. DAG 정의
@dag(
     dag_id         = "06_multi_dag_2_transform",   # 수정
     description    = "mysql 대상으로한 ETL",        # 수정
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
    @task(task_id="transform")
    def transform(  ):
        # 1. conf로 전달된 내용 획득

        # 2. 해당 경로에서 파일을 읽어서 load (json -> list[dict] )

        # 3. 획득한 데이터를 변환처리(전처리)->화씨데이터구성
        # return transform_rows( rows )

        # 4. list[dict] -> csv 저장

        # 5. csv 경로 변환
        return "csv 경로(실버)" 

    csv_path = transform()
    
    # 3-2. TriggerDagRunOperator를 이용하여 다음 DAG 가동 
    trigger = TriggerDagRunOperator(
            task_id         = "trigger_load",
            trigger_dag_id  = "06_multi_dag_3_load",        # 3번 dag 구동하겠다 지정
            conf            = { "csv_path" : csv_path },    # dag 구동시 전달할 데이터 구성 (dag와 dag는 conf로)
            trigger_run_id  = "from__{{ run_id }}",         # 누가 3번 dag를 가동시키는지 트리거 원인(시작) id  
            skip_when_already_exists = True,                # 위에서 설정한 run_id가 이미 존재하면 생략
            logical_date             = None,                # 별도의 논리적 날짜 세팅 X (run_id에 이미 존재)    
            fail_when_dag_is_paused  = True,                # 대상 dag(2번)이 pause 상태면 오류로 처리   
            wait_for_completion      = False                # dag가 완료될 때까지 대기 보장 X
        )
    pass

    # 3-3. 의존성
    csv_path >> trigger

# 4. DAG 생성
multi_dag_2_transform()