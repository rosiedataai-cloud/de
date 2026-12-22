'''
- 고객데이터 전달 -> 평가 -> 응답
- pydantic 라이브러리를 사용하여 구조, 유효성 검사 등 자동 제공

    - 요청 데이터 => [{},{},{}]
        [
            {
                "user_id    : "guest01"         # 고객ID
                "income"    :  500000           # 소득
                "loan_amt"  :  1000000          # 대출 총액
            }
            ,...
        ]
    - 응답 데이터 => [{},{},{}]
        [
            {
                "user_id    : "guest01"         # 고객ID
                "credit_score" : 900            # 0점 ~ 1000점
                "grade"     :  A                # S급, A급, B급, C급, ...
            }
            ,...
        ]
'''

# 1. 모듈 가져오기
from fastapi import FastAPI         # 앱
from pydantic import BaseModel      # 요청/응답시 데이터의 구조 정의하는 슈퍼클래스 -> 해당 클래스를 상속받으며 구현
from typing import List             # 요청/응답시 데이터 구조의 타입 정의시 사용
import random                       # 신용평가시 활용

# 2. 앱 생성
app = FastAPI()

# 3. 요청/응답 데이터의 구조 정의 -> class
class ReqData(BaseModel):
    user_id  : str
    income   : int
    loan_amt : int  
    pass 
class ResData(BaseModel):
    user_id  : str
    credit_score : int
    grade    : str
    pass


# 4. 라우팅 구성 (특정 URL의 요청을 특정 함수가 처리 패턴 정의)
@app.get("/")
def home():
    return {"msg":"홈페이지"} # 응답은 dict -> 자동으로 객체 직렬화 -> 문자열 -> json

