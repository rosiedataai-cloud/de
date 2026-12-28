# 목표
- airflow 기본 구성 습득
- 사용법 습득

# 세팅
- 도커파일, 패키지문서, 도커 컴포즈 파일 위치
- 컨테이너 생성
```
# 생성
docker compose up -d --build
# 삭제
docker compose down
```

- 대시보드 접속
```
http://localhost:8080
```

- ID : admin
- 비번 확인
```
    docker compose exec airflow cat /opt/airflow/simple_auth_manager_passwords.json.generated
```

- 로컬 PC(호스트 PC, 개발 PC) 
```
pip install apache-airflow-providers-amazon boto3>=1.35
```

# 버전별 특징
- TASK 구성법
    - airflow 1.x : 
        - task 구성은 `오퍼레이터` 중심으로 => task 생성
    - airflow 2.x : 
        - `task flow` 중심으로 오퍼레이터 구성 @task 등장, 하이브리드(@task, 오퍼레이터) => task 생성
    - airflow 3.x : 
        - task flow `sdk` 중심으로 api 개편, 진입로 일원화됨, 하이브리드(@task, 오퍼레이터) => task 생성


# mysql 접속 후 확인
```
mysql -u root -p
Enter password: 
Welcome to the MySQL monitor.  Commands end with ; or \g.
Your MySQL connection id is 11
Server version: 8.0.46 MySQL Community Server - GPL

Copyright (c) 2000, 2026, Oracle and/or its affiliates.

Oracle is a registered trademark of Oracle Corporation and/or its
affiliates. Other names may be trademarks of their respective
owners.

Type 'help;' or '\h' for help. Type '\c' to clear the current input statement.

mysql> use my_datawarehouse;
Reading table information for completion of table and column names
You can turn off this feature to get a quicker startup with -A

Database changed
mysql> show tables;
+----------------------------+
| Tables_in_my_datawarehouse |
+----------------------------+
| sensor_readings            |
+----------------------------+
1 row in set (0.00 sec)
```


# AWS 연동
- airflow 대시보드 > 홈 > 관리자 > + 커넥션 추가 >