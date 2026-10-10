from fastapi import FastAPI
from Schemas.chat_model import ChatModel
import requests
from dotenv import load_dotenv
import os
import json
load_dotenv()

app=FastAPI()

@app.get("/")
def health():
    return{
        "status":"healthy"
    }


@app.post("/chat")
def chat_completion(req:ChatModel):
    url=os.getenv("URL","http://localhost:11434/api/chat")
    response=requests.post(url,json=req.model_dump())
    print(f"chat_req:::{req}")
    # temp=response.json
    print(f"chat_response:::{response.text}")
    temp_output=response.text
    final_response=json.loads(temp_output)
    return{
        "response":final_response
    }
