# Product Requirements Document (PRD)

**Project Title:** Agentic Translation Auditor (Semantic Translation Reviewer)
**Category:** Python - AI Agents & Orchestration
**Target Audience:** Translators, Localization Engineers.

## 1. Executive Summary & Objective
The Agentic Translation Auditor accepts a source text (e.g., English) and a translated text (e.g., Spanish). Instead of just translating, it acts as a bilingual auditor, analyzing the semantic accuracy of the translation. It points out idioms lost in translation, tone mismatches, and grammatical errors, giving it an overall quality score.

## 2. Core Features & Capabilities
- **Dual Input Processing:** Takes an original text and a translated text.
- **Semantic Audit:** Uses the LLM to perform a deep semantic comparison rather than a literal word-for-word check.
- **Actionable Feedback:** Outputs a detailed markdown report with a score out of 10 and specific correction suggestions.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Key Libraries:** `openai`, `argparse`

### 3.1 Required Directory Structure
```text
Semantic_Translation_Reviewer/
├── Semantic_Translation_Reviewer_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   └── translation_auditor.py
└── tests/
    └── test_translation_auditor.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** Localization QA Tooling.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Initial setup for Agentic Translation Auditor`.
  - **Commit 2:** Message: `Add CLI inputs for source and target texts`.
  - **Commit 3:** Message: `Implement LLM-driven semantic auditing logic`.

## 5. Security & Edge Cases
- **Language Agnostic:** The prompt should be written to support any pair of languages, without hardcoding Spanish or English, dynamically adapting based on the input text itself.
