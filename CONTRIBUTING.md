# Contributing

Thanks for your interest in Smart Calendar Conflict Resolver.

## Setup

- Python 3.9 or newer
- pip install -r requirements.txt
- python -m unittest discover -s tests -v

## Process

- Open an issue first for policy, validation, or prompt changes.
- Conflict detection and final schedule validation belong in code, not only in the prompt.
- Add tests with fake model replies: overlapping results, deleted meetings, fenced JSON, malformed replies.
- Use synthetic schedules only. Never commit real calendars or API keys.
