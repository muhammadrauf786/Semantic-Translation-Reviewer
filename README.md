# Semantic Translation Reviewer: LLM Judge for Translation Quality

A small Python command line experiment in semantic translation review: give it a source sentence and a translated sentence, and a language model is asked to judge idiom and cultural localization, tone and intent, and target language fluency, returning a Markdown report with a score out of ten.

Full write-up: https://muhammadrauf.com/semantic-translation-review-llm-judge-python/

## Scope, read first

This is a judge prompt sketch, not localization QA evidence. Without the model package or API key it prints a mock audit scoring 8/10 and exits successfully, without reading the translation. The score in a live report is never parsed or range checked, so 99/10 passes through. There is no language pair, context, glossary, placeholder, number, or terminology check, no batch or file mode, and no saved history. Live judgement quality was not verified in the 2026-12-27 check because the model package was unavailable.

## Features

- Source and target command line inputs, any language pair the model can infer
- Judge prompt covering idiom, tone and intent, and fluency
- Markdown report requested with score, strengths, flaws, and suggested translation
- Bundled idiom example: raining cats and dogs, translated literally into Spanish

## Installation

```bash
git clone https://github.com/muhammadrauf786/Semantic-Translation-Reviewer.git
cd Semantic-Translation-Reviewer
pip install -r requirements.txt
python src/translation_auditor.py --source "It is raining cats and dogs." --target "Está lloviendo gatos y perros."
```

Set OPENAI_API_KEY in your environment for a live run. Python 3.9 or newer.

## Testing

```bash
python -m unittest discover -s tests -v
```

One import test exists and passed in the 2026-12-27 check. Probes that day found the mock 8/10 report with success exit when the package or key is missing, empty source and target accepted, fake replies scoring 99/10 or carrying no score printed unchanged, API errors and empty replies returned as error report text, and source and target pasted into the judge prompt without delimiters.

## Limitations

- Mock audit with an 8/10 score when the package or key is missing, success exit
- Score never parsed, clamped, or required, report format never validated
- No language pair, audience, formality, glossary, or reference translation input
- No deterministic checks for numbers, placeholders, tags, empty targets, or terminology
- Empty and very long inputs accepted, no length, cost, or context guard
- Hardcoded model, unpinned dependency, no timeout, retry, or temperature setting
- Source and target printed to terminal and sent to the provider, no redaction or data handling note
- One segment per run, nothing saved, one import test only

## Contributing

See CONTRIBUTING.md. Failure behaviour and score parsing changes need tests first.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related AI automation work: https://muhammadrauf.com/ai-solutions/
