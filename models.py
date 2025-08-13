from pydantic import BaseModel

# 챗봇 입력 검증용
class ChatRequest(BaseModel):
    user_id : str # 챗봇을 사용하는 사용자 정보
    message : str

# 챗봇 출력 검증용
class ChatResponse(BaseModel):
    response : str