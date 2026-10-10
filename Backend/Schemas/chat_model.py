from pydantic import BaseModel
from typing import Dict,List

class ChatModel(BaseModel):
    model:str
    messages:List[Dict[str,str]]
    stream:bool=False