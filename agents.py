def discovery_agent(sector, location, company_search):
    return company_search(sector, location)


def research_agent(company, web_research, decision_maker_search):
    research = web_research(company)
    decision_maker = decision_maker_search(company)

    return {
        **research,
        "decision_maker": decision_maker
    }


def qualification_agent(research):
    score = 0

    if research["fleet_evidence"]:
        score += 30

    if research["fleet_size"] >= 50:
        score += 25

    if research["industry"] in [
        "Logistics",
        "Transportation",
        "Distribution"
    ]:
        score += 25

    if research.get("decision_maker"):
        score += 20

    if score >= 70:
        priority = "High"
    elif score >= 40:
        priority = "Medium"
    else:
        priority = "Low"

    research["qualification_score"] = score
    research["priority"] = priority

    return research


def outreach_agent(lead, ask_llm):

    sales_name = "Bassam Zakharia"
    sales_position = "Sales Manager"
    sales_company = "HandHeldsPro"
    sales_email = "bzakharia@handheldspro.com"
    sales_phone = "+966 55 491 7667"

    company = lead["company_name"].strip()
    decision_maker = lead["decision_maker"]["name"]

    prompt = f"""
Write a short professional sales email.

Verified information:
Company: {company}
Industry: {lead["industry"]}
Location: {lead["location"]}
Fleet size: {lead["fleet_size"]}
Decision maker: {decision_maker}
Job title: {lead["decision_maker"]["job_title"]}

Sender:
Name: {sales_name}
Position: {sales_position}
Company: {sales_company}
Email: {sales_email}
Phone: {sales_phone}

Rules:
- Mention the company name exactly as provided.
- Mention the decision maker's name.
- You may mention GPS fleet tracking as a general business solution.
- Do not invent company problems.
- Do not invent services or features.
- Do not use any company name other than the verified company and sender company.
- Do not use placeholders.
- Do not claim that the email was sent.
- Keep the email under 100 words.
- Return only the email body.
"""

    message = ask_llm(prompt)

    

    lead["company_name"] = company
    lead["outreach_message"] = message.strip() 

    return lead