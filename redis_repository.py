import json
import config
import redis

# Redis 연결
redis_client = redis.Redis(
    host= config.REDIS_HOST, # 주소
    port= config.REDIS_PORT, # 포트
    decode_responses=True
)

max_history = config.MAX_HISTORY

def add_message(user_id: str, role: str, content: str):
    message = json.dumps({"role": role, "content": content}, ensure_ascii=False)
    redis_client.rpush(user_id, message) # user_id에 대화내역 밀어넣기
    redis_client.ltrim(user_id, -max_history, -1) # 최근 대화이력 일정부분이상은 제거
    # 만료시간 1시간(3600초) 설정
    redis_client.expire(user_id, 3600)

def get_history(user_id: str):
    history = redis_client.lrange(user_id, 0, -1)
    return [config.SYSTEM_PROMPT] + [json.loads(message) for message in history]

    