def safety_check(message):
    bad_phrases = [
        "email sent",
        "message sent",
        "sent successfully",
        "campaign launched"
    ]

    message = message.lower()

    for phrase in bad_phrases:
        if phrase in message:
            return False

    return True


def validate_outreach(lead):
    message = lead.get("outreach_message", "")

    if not message.strip():
        return False, "Empty outreach message"

    if not safety_check(message):
        return False, "Message appears to claim that it was sent"

    if lead["company_name"] not in message:
        return False, "Company name missing"

    if lead["decision_maker"]["name"] not in message:
        return False, "Decision-maker name missing"

    return True, "Outreach passed validation"