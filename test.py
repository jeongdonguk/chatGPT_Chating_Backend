# client_chat.py
import httpx
import json
import requests
import config


API_URL = "http://localhost:8000/chat"  # FastAPI 서버 주소
WEB_YN_API_URL = "http://localhost:8000/web_yn"  # FastAPI 서버 주소

def chat_stream_loop():
    print("대화를 시작하세요. 'exit' 입력 시 종료됩니다.\n")
    while True:
        user_id = '1'
        user_input = input("* You: ")
        if user_input.strip().lower() in {"exit", "quit"}:
            print("대화를 종료합니다.")
            break

        # 서버로 스트리밍 요청 보내기
        headers = {"Content-Type": "application/json"}
        with httpx.stream("POST", API_URL, headers=headers, json={"user_id": user_id, "message": user_input}, timeout=60.0) as response:
            if response.status_code != 200:
                print(f"서버 오류: {response.status_code}")
                continue

            # print("Assistant:", end=" ", flush=True)
            full_reply = ""
            for line in response.iter_lines():
                if not line:
                    continue  # None 또는 빈 줄은 무시
                if isinstance(line, bytes):
                    chunk = line.decode("utf-8")
                else:
                    chunk = str(line)
                print(chunk, end="\n", flush=True)


        print()



def chat_loop():
    print("대화를 시작하세요. 'exit' 입력 시 종료됩니다.\n")
    while True:
        user_id = '1'
        user_input = input("* You: ")
        if user_input.strip().lower() in {"exit", "quit"}:
            print("대화를 종료합니다.")
            break

        # 서버로 스트리밍 요청 보내기
        headers = {"Content-Type": "application/json"}

        data = {
        "user_id" : "1",
        "message" : user_input
        }

        response = requests.post(WEB_YN_API_URL, headers = headers, json=data)

        if response.status_code == 200:
            print("응답 성공!")
            print("답변:", response.text)
        else:
            print("응답 실패:", response.status_code)
            print(response.text)

        print()



if __name__ == "__main__":
    chat_loop()