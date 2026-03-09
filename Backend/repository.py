from sqlalchemy import text


from sqlalchemy import text
from datetime import datetime
import dateparser


def normalize_datetime(date_value, time_value):

    now = datetime.now()
    parsed_date = dateparser.parse(str(date_value)) if date_value else None
    if parsed_date:
        date_value = parsed_date.date()
    else:
        date_value = now.date()

    parsed_time = dateparser.parse(str(time_value)) if time_value else None
    if parsed_time:
        time_value = parsed_time.time().replace(microsecond=0)
    else:
        time_value = now.time().replace(microsecond=0)

    return date_value, time_value


def insert_interaction(db, data):

    date_value, time_value = normalize_datetime(
        data.get("date"),
        data.get("time")
    )

    query = text("""
    INSERT INTO interactions
    (
        hcp_name,
        interaction_type,
        date,
        time,
        attendees,
        topics_discussed,
        sentiment,
        follow_up_actions,
        materials_shared,
        outcomes
    )
    VALUES
    (
        :hcp_name,
        :interaction_type,
        :date,
        :time,
        :attendees,
        :topics_discussed,
        :sentiment,
        :follow_up_actions,
        :materials_shared,
        :outcomes
    )
    """)

    db.execute(
        query,
        {
            "hcp_name": data.get("hcp_name"),
            "interaction_type": data.get("interaction_type"),
            "date": date_value,
            "time": time_value,
            "attendees": data.get("attendees"),
            "topics_discussed": data.get("topics_discussed"),
            "sentiment": data.get("sentiment"),
            "follow_up_actions": data.get("follow_up_actions"),
            "materials_shared": data.get("materials_shared"),
            "outcomes": data.get("outcomes"),
        }
    )

    db.commit()