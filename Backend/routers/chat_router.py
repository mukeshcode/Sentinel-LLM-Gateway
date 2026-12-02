import json
import os

import requests
from fastapi import APIRouter

from schemas.chat_model import ChatModel

router = APIRouter(tags=["chat"])

def decide_model(req : ChatModel) : 
    messages_dict = req.model_dump()
    # print(f"Type ; {type(messages)}")
    user_msg = []
    messages = messages_dict.get('messages')
    for msg in messages : 
        if msg.get('role') == 'user' : 
            user_msg.append(msg.get('content'))

    user_msg_str = (" ".join(user_msg)).lower()
    print(f"User msg str : {user_msg_str}")
    if "think" in user_msg_str :
        req.model = 'qwen2.5:3b'
    else :
        req.model =  "llama3.2:1b"

@router.post("/chat")
def chat_completion(req: ChatModel):
    print(f"chat model : {req}")
    if not req.model:
        print(f"Inside if :{req.model}") 
        decide_model(req)

    url = os.getenv("URL", "http://localhost:11434/api/chat")
    response = requests.post(url, json=req.model_dump(), timeout=60)
    print(f"Prompt : {req.model_dump()}")
    response.raise_for_status()
    print(f"chat_req:::{req}")
    print(f"chat_response:::{response.text}")
    return {"response": json.loads(response.text)}

