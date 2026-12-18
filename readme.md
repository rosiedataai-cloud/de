# 목표
- airflow 기본 구성 습득
- 사용법 습득

# 세팅
- 도커파일, 패키기 문서, 도커 컴포즈 파일 위치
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
pip install 
```