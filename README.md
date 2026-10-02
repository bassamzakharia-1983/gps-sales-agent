# GPS Sales Prospecting Multi-Agent System

## Project Overview

This project is a simple multi-agent AI system for B2B sales prospecting
for a GPS and fleet-tracking company.

The system helps identify potential companies, research them, find a
decision-maker, qualify the lead, and generate a personalized outreach
draft.

This project was developed as a university course capstone project.

## How to Run

### 1. Install Python

Use Python 3.11 or later.

### 2. Install the required packages

Open a terminal in the project folder and run:

```bash
pip install -r requirements.txt
```

### 3. Install and run Ollama

Install Ollama and make sure the Qwen 2.5 7B model is available:

```bash
ollama pull qwen2.5:7b
```

Then start Ollama:

```bash
ollama serve
```

### 4. Run the project

Run:

```bash
python main.py
```

The system will run the prospecting pipeline and generate an outreach draft.

### 5. Run the tests

Run:

```bash
pytest tests/test_system.py -v
```

The tests check qualification, safety, and outreach validation.

## Agents

The system contains four agents:

1. **Lead Discovery Agent**
   - Finds potential companies based on industry and location.

2. **Company Research Agent**
   - Collects company information and identifies a potential
     decision-maker.

3. **Qualification and Prioritization Agent**
   - Scores the lead based on fleet size, industry, available evidence,
     and decision-maker information.

4. **Outreach Agent**
   - Uses a local LLM to generate a short personalized sales message.

## Tools

The project uses MCP tools for:

- Company search
- Company research
- Decision-maker search

The system also uses Ollama with the Qwen 2.5 7B model to generate
outreach drafts.

## Memory

Lead information is stored in:

```text
data/leads.json
```

This provides simple shared memory between pipeline runs.

## Safety

The system includes a safety validation layer.

It checks that:

- The outreach message is not empty.
- The message does not falsely claim that an email was sent.
- The company name is included.
- The decision-maker name is included.

The system only creates outreach drafts. It does not send emails.

## Limitations

This project uses demo company data for the course demonstration.
The company search, research, and decision-maker tools are simplified
examples and are not connected to live commercial databases.

The system generates outreach drafts only. It does not send emails or
contact companies automatically.

## Project Structure

```text
gps_sales_project/
│
├── main.py
├── agents.py
├── tools.py
├── memory.py
├── safety.py
├── requirements.txt
├── README.md
│
├── data/
│   └── leads.json
│
└── tests/
    └── test_system.py
```
