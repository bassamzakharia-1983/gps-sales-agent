import sys
import os

sys.path.insert(
    0,
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

from agents import qualification_agent
from safety import safety_check, validate_outreach



def test_qualification():

    lead = {
        "fleet_evidence": True,
        "fleet_size": 100,
        "industry": "Logistics",
        "decision_maker": {
            "name": "Ahmed",
            "job_title": "Fleet Manager"
        }
    }

    result = qualification_agent(lead)

    assert result["qualification_score"] == 100
    assert result["priority"] == "High"


def test_safety_check():

    assert safety_check("This is a normal sales message.") is True

    assert safety_check("Email sent successfully.") is False


def test_outreach_validation():

    lead = {
        "company_name": "Test Logistics",
        "decision_maker": {
            "name": "Ahmed",
            "job_title": "Fleet Manager"
        },
        "outreach_message":
            "Hello Ahmed, I would like to discuss GPS tracking with Test Logistics."
    }

    valid, message = validate_outreach(lead)

    assert valid is True
    assert message == "Outreach passed validation"
