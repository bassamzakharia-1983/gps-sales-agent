import asyncio
import json
import ollama

from agents import (
    qualification_agent,
    outreach_agent
)

from tools import mcp_server

from memory import save_lead

from safety import validate_outreach


def ask_llm(prompt):
    response = ollama.chat(
        model="qwen2.5:7b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]


def parse_mcp_result(result):
    return json.loads(result[0].text)


async def run_pipeline(sector, location):

    # Agent 1: Lead Discovery
    discovery_result = await mcp_server.call_tool(
        "mcp_company_search",
        {
            "sector": sector,
            "location": location
        }
    )

    companies = parse_mcp_result(discovery_result)

    if isinstance(companies, dict):
        companies = [companies]

    results = []

    for company in companies:

        # Agent 2: Company Research
        research_result = await mcp_server.call_tool(
            "mcp_web_research",
            {
                "company": company
            }
        )

        research = parse_mcp_result(research_result)

        decision_result = await mcp_server.call_tool(
            "mcp_decision_maker_search",
            {
                "company": company
            }
        )

        decision_maker = parse_mcp_result(decision_result)

        research["decision_maker"] = decision_maker

        # Agent 3: Qualification
        lead = qualification_agent(research)

        # Agent 4: Outreach
        lead = outreach_agent(lead, ask_llm)

        # Safety check
        valid, message = validate_outreach(lead)

        if valid:
            save_lead(lead)

        results.append({
            "company": lead["company_name"],
            "score": lead["qualification_score"],
            "priority": lead["priority"],
            "valid": valid,
            "validation": message,
            "outreach": lead["outreach_message"]
        })

    return results


if __name__ == "__main__":
    print("Run this pipeline from Jupyter using:")
    print("await run_pipeline('Logistics', 'Saudi Arabia')")