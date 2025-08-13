import os
from openai import OpenAI
import config


client = OpenAI(api_key=config.OPENAI_API_KEY)

def stream_chat_response(messages: list):
    # print('list : ', messages)
    return client.chat.completions.create(
        model= config.GPT_MODEL_MINI,
        messages=messages,
        temperature=0.7,
        stream=True
    )

def chat_response(messages: list):
    # print('list : ', messages)
    return client.chat.completions.create(
        model= config.GPT_MODEL_MINI,
        messages=messages,
        temperature=0.7
    )

def get_keyword_by_gpt(messages: list):
    # print('list : ', messages)
    return client.chat.completions.create(
        model= config.GPT_MODEL_MINI,
        messages=messages,
        temperature=0.6
    )
