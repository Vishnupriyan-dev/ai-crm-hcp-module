from langchain.tools import tool
from Backend.repository import insert_interaction
from Backend.db import SessionLocal


# Shared interaction schema
INTERACTION_FIELDS = [
    "hcp_name",
    "interaction_type",
    "date",
    "time",
    "attendees",
    "topics_discussed",
    "sentiment",
    "follow_up_actions",
    "materials_shared",
    "outcomes"
]


# -----------------------------
# 1️⃣ LOG INTERACTION TOOL
# -----------------------------
@tool("log_interaction_tool")
def log_interaction_tool(
    hcp_name: str = "",
    interaction_type: str = "",
    date: str = "",
    time: str = "",
    attendees: str = "",
    topics_discussed: str = "",
    sentiment: str = "",
    follow_up_actions: str = "",
    materials_shared: str = "",
    outcomes: str = ""
) -> dict:
    """
    Extract structured interaction details from user conversation.
    """

    return {
        "hcp_name": hcp_name,
        "interaction_type": interaction_type,
        "date": date,
        "time": time,
        "attendees": attendees,
        "topics_discussed": topics_discussed,
        "sentiment": sentiment,
        "follow_up_actions": follow_up_actions,
        "materials_shared": materials_shared,
        "outcomes": outcomes
    }


# -----------------------------
# 2️⃣ EDIT INTERACTION TOOL
# -----------------------------
@tool("edit_interaction_tool", return_direct=True)
def edit_interaction_tool(field: str, new_value: str) -> dict:
    """
    Modify a specific interaction field.
    """

    if field not in INTERACTION_FIELDS:
        return {
            "error": f"{field} is not a valid interaction field"
        }

    return {
        "field": field,
        "new_value": new_value
    }


# -----------------------------
# 3️⃣ VALIDATE TOOL
# -----------------------------
@tool("validate_interaction_tool")
def validate_interaction_tool(
    hcp_name: str = "",
    interaction_type: str = "",
    date: str = "",
    time: str = "",
    topics_discussed: str = ""
) -> dict:
    """
    Validate required CRM interaction fields.
    """

    required_fields = {
        "hcp_name": hcp_name,
        "interaction_type": interaction_type,
        "date": date,
        "time": time,
        "topics_discussed": topics_discussed
    }

    missing = [field for field, value in required_fields.items() if not value]

    return {
        "valid": len(missing) == 0,
        "missing_fields": missing
    }

# -----------------------------
# 4️⃣ CONFIRM TOOL
# -----------------------------
@tool("confirm_interaction_tool")
def confirm_interaction_tool(confirm: str) -> dict:
    """
    Confirm whether the user approves storing the interaction.
    """

    confirm = confirm.lower().strip()

    approved = confirm in ["yes", "y", "true", "confirm", "ok"]

    return {
        "confirmed": approved
    }


# -----------------------------
# 5️⃣ INSERT TOOL
# -----------------------------
@tool("insert_interaction_tool")
def insert_interaction_tool(
    hcp_name: str = "",
    interaction_type: str = "",
    date: str = "",
    time: str = "",
    attendees: str = "",
    topics_discussed: str = "",
    sentiment: str = "",
    follow_up_actions: str = "",
    materials_shared: str = "",
    outcomes: str = ""
) -> dict:
    """
    Store interaction record in the database.
    """

    db = SessionLocal()

    try:

        payload = {
            "hcp_name": hcp_name,
            "interaction_type": interaction_type,
            "date": date,
            "time": time,
            "attendees": attendees,
            "topics_discussed": topics_discussed,
            "sentiment": sentiment,
            "follow_up_actions": follow_up_actions,
            "materials_shared": materials_shared,
            "outcomes": outcomes
        }

        insert_interaction(db, payload)

        return {
            "status": "success",
            "message": "Interaction logged successfully"
        }

    finally:
        db.close()