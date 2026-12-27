# Smart Calendar Conflict Resolver: AI Meeting Rescheduling in Python

A small Python experiment in AI calendar conflict resolution. It loads a day schedule from JSON, asks a language model to resolve a clash with a new high priority meeting, and prints the proposed schedule as JSON.

Full write-up: https://muhammadrauf.com/ai-calendar-conflict-resolver-python/

## Scope, read first

All conflict logic lives in the prompt. The code does no overlap detection, no time parsing, no free slot search, and no validation of the returned schedule, so an overlapping, shortened, deleted, or invented meeting can pass through as valid JSON. Medium priority has no stated policy. Working hours, buffers, dates, time zones, and attendees do not exist. When the model package or API key is missing, or the model call fails, the original unresolved schedule is printed under the proposed schedule banner with exit zero. Live model behaviour was not verified in the 2026-12-27 check because the package was unavailable.

## Features

- JSON schedule loading with clear errors and exit one on missing or malformed files
- Prompt rules: low priority may shift or cancel, high priority forces a different slot
- Code fence stripping before JSON parsing of the model reply
- Command line interface with required schedule and new meeting flags

## Installation

```bash
git clone https://github.com/muhammadrauf786/Smart-Calendar-Conflict-Resolver.git
cd Smart-Calendar-Conflict-Resolver
pip install -r requirements.txt
python src/calendar_agent.py --schedule mock_schedule.json --new-meeting "Urgent Sync with CEO from 10:00 to 11:00"
```

Set OPENAI_API_KEY in your environment for a live run. Python 3.9 or newer.

## Testing

```bash
python -m unittest discover -s tests -v
```

One test exists and passed in the 2026-12-27 check. Probes that day found exit one for missing and malformed schedule files, a JSON object or string schedule accepted and echoed as the proposed schedule, and the unresolved sample day printed as a proposal with exit zero when the package was absent.

## Limitations

- No overlap detection or schedule validation in code, prompt rules only
- Medium priority policy undefined, no working hours, buffers, or time zones
- Returned meetings may be deleted, renamed, shortened, or invented unchecked
- Meeting titles and request text are embedded in the prompt, injection surface
- Missing package, key, or model error prints unresolved day as proposal, exit zero
- Hardcoded dated model, unpinned dependency, no timeout or retry
- One import test only, no fake reply or conflict tests

## Contributing

See CONTRIBUTING.md. Validation and policy changes need fake model reply tests first.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related AI automation work: https://muhammadrauf.com/ai-solutions/
