from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse
from models import ChatRequest
from redis_repository import add_message, get_history
from gpt_api import stream_chat_response, chat_response, get_keyword_by_gpt
import config
import time
import json
# uvicorn main:app --host 0.0.0.0 --port 8000

app = FastAPI()

# 스트리밍 답변이 필요한 경우
@app.post("/stream_chat")
async def chat_stream_ans(req: ChatRequest):
    # print('req : ',req)
    add_message(req.user_id, "user", req.message)
    messages = get_history(req.user_id)

    def event_stream():
        full_reply = ""
        for chunk in stream_chat_response(messages):
            token = chunk.choices[0].delta.content
            if token:
                full_reply += token
                yield token  # 스트리밍 반환

        add_message(req.user_id, "assistant", full_reply)

    return StreamingResponse(event_stream(), media_type="text/plain")

# 스트리밍 답변이 필요없는 경우
@app.post("/chat")
async def chat_ans(req: ChatRequest):
    # print('req : ',req)
    s_time = time.time()
    add_message(req.user_id, "user", req.message)
    messages = get_history(req.user_id)

    response = chat_response(messages)
    add_message(req.user_id, "assistant", response.choices[0].message.content)

    return {
        "user_id" : req.user_id,
        "message" : req.message,
        # "prompt_message" : messages,
        "answer": response.choices[0].message.content,
        "usage": {
            "input_tokens": response.usage.prompt_tokens,
            "output_tokens": response.usage.completion_tokens,
        },
        "process_time" : str(round(time.time() - s_time , 3)) + "초"
    }


@app.post("/web_yn")
async def web_search_keyword(req: ChatRequest):
    # print('req : ',req)
    # add_message(req.user_id, "user", req.message)
    # messages = get_history(req.user_id)
    message = [config.SYSTEM_PROMPT_WEB_YN]
    message += [{"role": "system", "content": req.message}]
    content = get_keyword_by_gpt(message).choices[0].message.content
    # 응답 파싱
    content = json.loads(content)
    print(content)

    result = {"search_YN": content['search_YN'], "keywords": content['keywords'],}


    return result
