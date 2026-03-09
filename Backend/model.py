from pydantic import BaseModel,Field
from typing import Optional
from datetime import date,time
class ChatRequest(BaseModel):
    message:str

class Final_log(BaseModel):
     hcp_name:str=Field(...,min_length=2,max_length=100)
     interaction_type: Optional[str] = None
     date:str
     time:str
     attendees: Optional[str] = None
     topics_discussed:str=Field(...,min_length=2,max_length=100)
     sentiment:str=Field(...,min_length=2,max_length=100)
     follow_up_actions:Optional[str]=None
     materials_shared:Optional[str]=None
     outcomes:Optional[str]=None