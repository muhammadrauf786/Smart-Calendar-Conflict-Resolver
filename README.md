# AI Schedule Planner Agent (Smart Calendar Conflict Resolver)

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
The Smart Calendar Conflict Resolver acts as a virtual scheduling assistant. When provided with a current calendar schedule (in JSON) and a new, high-priority meeting request, the agent autonomously identifies conflicts, logically reschedules or cancels lower-priority meetings, and outputs a newly proposed, conflict-free schedule in JSON format.

## Features
- **JSON State Parsing:** Reads and understands current calendar state and priorities.
- **Agentic Rescheduling:** Instructs the LLM to apply human-like logical constraints to shift meetings.
- **Strict Output Constraints:** Enforces a rigid JSON output format to integrate easily into a broader system.

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.

## Usage
Provide the path to the current schedule and the details of the new meeting:
```bash
python src/calendar_agent.py --schedule mock_schedule.json --new-meeting "Urgent Sync with CEO from 10:00 to 11:00"
```
