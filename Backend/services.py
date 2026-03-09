# Handles all interaction requests using the LangGraph agent
import time
from groq import RateLimitError

def interaction_service(agent, message):

    for attempt in range(3):

        try:
            result = agent.invoke({
                "messages": [
                    {"role": "user", "content": message}
                ]
            })

            messages = result["messages"]

            for msg in reversed(messages):
                if hasattr(msg, "tool_calls") and msg.tool_calls:
                    for call in msg.tool_calls:
                        if call["name"] == "log_interaction_tool":
                            return call["args"]

            return {}

        except RateLimitError:
            time.sleep(35)

    return {}