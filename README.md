# Agentic Translation Auditor (Semantic Translation Reviewer)

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
The Agentic Translation Auditor is an AI agent that performs deep semantic analysis of translated text. Instead of relying on literal, word-for-word translation, it acts as a bilingual QA tester, pointing out lost idioms, tone mismatches, and grammatical flaws between the original source and the translated target.

## Features
- **Language Agnostic:** Analyzes any language pair supported by the LLM.
- **Semantic Audit:** Focuses on meaning, tone, and cultural nuance rather than just grammar.
- **Actionable Report:** Outputs a Markdown report with a score out of 10 and specific improvement suggestions.

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.

## Usage
Run the auditor via CLI:
```bash
python src/translation_auditor.py --source "It's raining cats and dogs." --target "Está lloviendo gatos y perros."
```
