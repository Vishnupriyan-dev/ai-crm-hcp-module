from fastapi import FastAPI,Depends 
from sqlalchemy.orm import Session
from Backend.db import get_db
from Backend.agent import agent
from Backend.tool import validate_interaction_tool
from Backend.model import Final_log
from Backend.repository import insert_interaction
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/chat")
def chat(data: dict):

    message = data["message"]

    result = agent.invoke({
        "messages": [
            {"role": "user", "content": message}
        ]
    })

    messages = result["messages"]

    for msg in reversed(messages):

        if hasattr(msg, "tool_calls") and msg.tool_calls:

            for call in msg.tool_calls:

                # Extraction
                if call["name"] == "log_interaction_tool":

                    extracted = call["args"]

                    validation = validate_interaction_tool.invoke(extracted)

                    return {
                        **extracted,
                        "validation": validation
                    }

                # Edit
                if call["name"] == "edit_interaction_tool":
                    return call["args"]

                # Validation direct call
                if call["name"] == "validate_interaction_tool":
                    return call["args"]

                # Confirmation
                if call["name"] == "confirm_interaction_tool":
                    return call["args"]

                # Insert
                if call["name"] == "insert_interaction_tool":
                    return call["args"]

    return {}

@app.post("/log")
def log_interaction(data: Final_log,db: Session = Depends(get_db)):
    try:
        insert_interaction(db, data.dict())
        return {"message": "Interaction logged successfully"}

    finally:
        db.close()