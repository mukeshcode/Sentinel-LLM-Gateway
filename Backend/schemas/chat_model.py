from pydantic import BaseModel
from typing import Dict,List,Optional

class ChatModel(BaseModel):
    model:Optional[str] = None
    messages:List[Dict[str,str]]
    stream:bool=False