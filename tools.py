from mcp.server.fastmcp import FastMCP


# Demo company data
DEMO_COMPANIES = [
    {
        "name": "Saudi Logistics Company",
        "industry": "Logistics",
        "location": "Saudi Arabia",
        "fleet_size": 200,
        "website": "https://sal.sa/home",
        "description": "A logistics company operating delivery vehicles across Saudi Arabia."
    },
    {
        "name": "Riyadh Transport Services",
        "industry": "Transportation",
        "location": "Saudi Arabia",
        "fleet_size": 1200,
        "website": "https://riyadhtransportservices.com/",
        "description": "A transportation company managing commercial vehicles."
    },
    {
        "name": "Hafil Transportation Company ",
        "industry": "School Transportation",
        "location": "Saudi Arabia",
        "fleet_size": 12000,
        "website": "https://hafil.com.sa/",
        "description": "A transportation company operating a large fleet."
    }
]


# Simple company search
def company_search(sector, location):
    results = []

    for company in DEMO_COMPANIES:
        if (
            company["industry"].lower() == sector.lower()
            and company["location"].lower() == location.lower()
        ):
            results.append(company)

    return results


# Simple company research
def web_research(company):
    return {
        "company_name": company["name"],
        "industry": company["industry"],
        "location": company["location"],
        "fleet_size": company["fleet_size"],
        "description": company["description"],
        "fleet_evidence": company["fleet_size"] > 0
    }


# Simple decision-maker search
def decision_maker_search(company):
    return {
        "name": "Sir",
        "job_title": "Fleet Operations Manager",
        "company": company["name"]
    }


# MCP server
mcp_server = FastMCP("GPS Sales Prospecting Tools")


@mcp_server.tool()
def mcp_company_search(sector: str, location: str) -> list:
    """Search for companies by sector and location."""
    return company_search(sector, location)


@mcp_server.tool()
def mcp_web_research(company: dict) -> dict:
    """Research a company."""
    return web_research(company)


@mcp_server.tool()
def mcp_decision_maker_search(company: dict) -> dict:
    """Find a potential decision-maker."""
    return decision_maker_search(company)