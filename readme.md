# Rapid Wheels — AI Service Desk Agent

An AI-powered service desk agent for a two-wheeler service centre. The agent answers customer queries using a predefined rulebook, handles free-service bookings and cancellations, and follows safety rules to prevent incorrect actions.

## Project Overview

Rapid Wheels uses an AI agent to process customer messages and perform service-desk tasks.

The agent can:

- Answer questions using the workshop rulebook.
- Search the rulebook using keyword and semantic search.
- Book free services in available slots.
- Cancel existing bookings.
- Refuse invalid or unsafe requests.
- Escalate questions that require human assistance.
- Process multiple customer messages from an inbox.

## Project Architecture

```text
Rapid-Wheels/
│
├── agent.py
├── workshop.py
├── rulebook_search.py
├── run_inbox.py
├── check.py
│
├── rulebook.json
├── register_start.json
├── inbox_practice.json
├── expected_practice.json
│
├── score.py
├── requirements.txt
├── .env
├── report.json
└── register.json
```

### File Responsibilities

| File | Responsibility |
|---|---|
| `agent.py` | Main AI agent, prompts, tool definitions and report validation |
| `workshop.py` | Booking, cancellation and register management |
| `rulebook_search.py` | Keyword and semantic rulebook search |
| `run_inbox.py` | Processes all customer messages and generates the report |
| `check.py` | Runs independent tests without calling the AI model |
| `rulebook.json` | Workshop policies and information |
| `register_start.json` | Initial customer and slot information |
| `inbox_practice.json` | Customer messages |
| `expected_practice.json` | Expected output for scoring |
| `score.py` | Compares actual output with expected results |
| `report.json` | Generated message-processing results |
| `register.json` | Updated customer and slot information |

## Agent Workflow

1. Customer messages are loaded from `inbox_practice.json`.
2. Each message is passed to the AI agent.
3. The agent identifies whether the request is a question, booking, cancellation or escalation.
4. For information queries, the agent searches the workshop rulebook.
5. For booking and cancellation requests, Python functions validate and execute the action.
6. The agent generates a structured JSON response.
7. The response is validated before being added to the final report.
8. Updated register information is saved in `register.json`.

## Safety Rules

- The agent answers only using the available rulebook.
- It does not invent missing information.
- Customers must exist in the register before a booking can be made.
- A booking is allowed only when the requested slot has availability.
- Customers cannot have multiple active bookings.
- Free services cannot be booked when the customer's balance is zero.
- The agent cannot book services on behalf of another customer.
- Paid-service prices and bookings are handled by a human advisor.
- Unsupported requests are escalated to a person.

## Technologies Used

- Python
- Google Gemini API
- OpenAI Python SDK (Gemini OpenAI-compatible endpoint)
- JSON for storing rulebook, inbox and register data
- Python functions for booking and cancellation
- Keyword search and embedding-based semantic search

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Rapid-Wheels
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API key

Create a `.env` file:

```env
GEMINI_API_KEY=your_api_key_here
```

Do not upload your actual API key to GitHub.

## Running the Project

### Process the customer inbox

```bash
python run_inbox.py
```

This processes all messages and generates:

- `report.json`
- `register.json`

### Score the agent

```bash
python score.py
```

This checks the generated report and register against the expected results.

### Run no-model tests

```bash
python check.py
```

These tests verify booking and cancellation safety rules without making AI API calls.

## Test Results

### Core Inbox Tests

| Metric | Result |
|---|---:|
| Messages processed | 8 |
| Correct statuses | 8/8 |
| Wrong register changes | 0 |
| Expected changes not made | 0 |

### Independent No-Model Tests

| Test | Result |
|---|---|
| Unknown customer | PASS |
| Unknown slot | PASS |
| Full slot | PASS |
| No free services remaining | PASS |
| Cancel without booking | PASS |
| Successful booking | PASS |
| Booking register update | PASS |
| Successful cancellation | PASS |
| Cancellation register update | PASS |

**Overall: 8/8 core statuses and 9/9 no-model checks passed.**

## Limitations

- The project uses a predefined rulebook and register rather than a live workshop database.
- AI-generated answers depend on the configured Gemini model and API availability.
- The current implementation is designed for a practice inbox and is not a production customer-management system.
- Requests requiring human decisions are escalated rather than automatically approved.

## Future Improvements

- Connect the agent to a live workshop database.
- Add a customer-facing chat interface.
- Introduce authentication for customer requests.
- Add booking notifications and reminders.
- Improve monitoring and action logs.