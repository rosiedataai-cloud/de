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
    # 적재할 데이터가 없으면 DB 연결을 열지 않고 바로 반환
    if not rows:
        print("적재할 센서 데이터가 없습니다.")
        return rows

    # 복합 유니크 키(sensor_id, timestamp) 충돌 시 에러 대신 온도값만 갱신(멱등성 보장)
    # MySQL 8.0.20+ 권장 문법인 AS new_row 별칭 사용 (VALUES() deprecation 경고 방지)
    sql = """
        INSERT INTO sensor_readings (sensor_id, timestamp, temperature_c, temperature_f)
        VALUES (%s, %s, %s, %s) AS new_row
        ON DUPLICATE KEY UPDATE
            temperature_c = new_row.temperature_c,
            temperature_f = new_row.temperature_f
    """ # ON DUPLICATE KEY UPDATE == 짧은 시간에 중복 데이터 발생 시 나중 데이터로 업데이트 처리 옵션

    # Airflow UI에 등록한 mysql_default Connection 사용
    hook = MySqlHook(mysql_conn_id="mysql_default")

    # 강사님 코드 version
    for row in rows:
        c = float(row["temperature_c"])
        f = float(row["temperature_f"])
        hook.run(sql, parameters=(row["sensor_id"], row["timestamp"], c, f, c, f))

    print(f"Load complete count : {len(rows)}")