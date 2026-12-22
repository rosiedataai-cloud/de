'''
- 센서 데이터 더미 구성
- 테이블 생성 sql등 필요한 사전 데이터, 쿼리문등 준비
'''

# 센서 데이터를 담은 테이블 생성 쿼리
CREATE_SENSOR_TABLE = """
CREATE TABLE IF NOT EXISTS sensor_readings (
    id INT AUTO_INCREMENT PRIMARY KEY,
    sensor_id VARCHAR(50) NOT NULL,
    timestamp DATETIME NOT NULL,
    temperature_c FLOAT NOT NULL,
    temperature_f FLOAT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY uq_sensor_timestamp (sensor_id, timestamp)
);
"""

from datetime import timezone
# EXTRACT 전용 함수
def extract_rows( context ):
    # 센서데이터를 수집한 시간을 ti의 실행시간 등 활용
    # 논리 날짜 없으면 dag_run 시작일 시간
    base = context.get("logical_date") or context["dag_run"].start_date
    # 기준시간 => UTC로 변환 => MYSQL용 DATETIME 문자열 포맷팅
    timestamp = base.astimezone(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    # 더미데이터 (팩토리 내 3개 센서 데이털을 한번에 구성 -> 반환, 더미)
    # 섭씨 데이터만 구성 => transform 에서 화씨 데이터를 처리
    rows = [
        {
            "sensor_id":    "oven-sensor-01",
            "timestamp":    timestamp,
            "temperature_c": 150.0
        },
        {
            "sensor_id":    "oven-sensor-02",
            "timestamp":    timestamp,
            "temperature_c": 145.0
        },
        {
            "sensor_id":    "oven-sensor-03",
            "timestamp":    timestamp,
            "temperature_c": 200.0
        }
    ]
    return rows 

def transform_rows( rows ):
        # 섭씨온도 값 -> 공식 -> 화씨 온도값 계산 후 세팅
        # 공식 : °F = (°C × 1.8) + 32
        for row in rows:
              # 데이터 1개 추출
              row["temperature_f"] = ( row["temperature_c"] * 1.8) + 32
        
        return rows

def load_rows( rows ):
    # 데이터 insert 처리 (airflow에서 진행)
    # 1. 모듈 가져오기
    from airflow.providers.mysql.hooks.mysql import MySqlHook

    # 2. sql 구성
    #    짧은 시간에 중복데이터(키 기준)가 발생시 나중 데이터로 업데이트 처리 옵션 추가
    #    현재 구조상으로 절대 발생 X, 실제상황에서는 그럴 수 있음  
    sql = """
        insert into sensor_readings
            (sensor_id, timestamp, temperature_c, temperature_f)
        values
            (%s,%s,%s,%s)
        on duplicate key update temperature_c=%s, temperature_f=%s
    """
    # 3. 훅 준비
    hook = MySqlHook(mysql_conn_id="mysql_default")

    # 4. 데이터 삽입(DB에 적재, 단순 구성, 3번 처리)
    for row in rows:
        # 보수적으로 값을 float() 타입 변환 처리
        # c, f 변수를 추출한 이유는 2곳 이상 사용되기 때문
        c = float(row["temperature_c"])
        f = float(row["temperature_f"])
        hook.run(sql, parameters=(row[], row[], c, f, c, f) )

    # 5. 로그 출력(예외 처리, 실제 처리된 개수 조회 등등 모두 제외)
    print(f"load 처리 완료 : {len(rows)}건 처리")

    
    pass