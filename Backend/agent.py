import os
from langchain_groq import ChatGroq
from langgraph.prebuilt import create_react_agent

from Backend.tool import (
    log_interaction_tool,
    edit_interaction_tool,
    validate_interaction_tool,
    confirm_interaction_tool,
    insert_interaction_tool
)

# Initialize LLM
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    GROQ_API_KEY = os.getenv("GROQ_API_KEY"),
    temperature=0
)


system_prompt = """
You are an AI CRM assistant for healthcare field representatives.

You have access to the following tools:

1. log_interaction_tool  
Extract structured interaction details from a user's natural language message.

2. edit_interaction_tool  
Modify a specific field in the extracted interaction data.

3. validate_interaction_tool  
Check whether required fields such as hcp_name, interaction_type, date, time, and topics_discussed are present.

4. confirm_interaction_tool  
Ask the user to confirm whether the interaction should be logged.

5. insert_interaction_tool  
Store the final validated interaction record in the database.

Workflow Rules:

1. First extract interaction data using log_interaction_tool.
2. If the user asks to change a field, use edit_interaction_tool.
3. After extraction, validate the data using validate_interaction_tool.
4. If validation passes, ask the user to confirm using confirm_interaction_tool.
5. After confirmation, store the interaction using insert_interaction_tool.
"""

agent = create_react_agent(
    llm,
    tools=[
        log_interaction_tool,
        edit_interaction_tool,
        validate_interaction_tool,
        confirm_interaction_tool,
        insert_interaction_tool
    ],
    prompt=system_prompt
)