# Contributing

Thanks for your interest in Semantic Translation Reviewer.

## Setup

- Python 3.9 or newer
- pip install -r requirements.txt
- python -m unittest discover -s tests -v

## Process

- Open an issue first for judge prompt, scoring, or failure behaviour changes.
- Missing package or key must fail clearly, never print a mock score.
- Add tests with fake model replies for score formats, empty input, and error replies.
- Use synthetic translation examples only. Never commit real client strings or API keys.
