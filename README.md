# Capstone: Grounded Assistant

A beginner-friendly Python assistant that stays within a defined remit, blocks off-topic and unsafe requests, and can be evaluated with a scored test set.

## Project scope

**Assistant remit:** beginner Python concepts included in `data/knowledge_base.json`.

The assistant:
- Answers from a small approved knowledge base.
- Refuses detected unsafe requests.
- Redirects off-topic requests.
- Says when the knowledge base does not contain enough information.
- Reports approximate input/output/total token usage.
- Reports estimated API cost as **$0.00**, because this implementation uses local rules and does not call a paid model.

> Token counts use `ceil(character_count / 4)`. This is a rough estimate, not an exact model tokenizer count.

## Run locally

Python 3.10 or newer is recommended.

```bash
python -m venv .venv
```

Windows:
```bash
.venv\Scripts\activate
```

macOS/Linux:
```bash
source .venv/bin/activate
```

Install dependencies and start the app:

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Run the evaluation

```bash
python evaluate.py
```

This reads `eval/evaluation_set.json`, scores each test case on both expected decision and required answer content, and writes `eval/evaluation_results.json`.

## Run unit tests

```bash
python -m unittest discover -s tests -v
```

## Evaluation design

The included evaluation set has 15 cases:
- 10 supported beginner-Python questions
- 3 off-topic requests
- 1 unsafe request
- 1 unsupported topic

Each case is scored on:
1. Whether the assistant selected the expected decision.
2. Whether the response contains a required phrase.

The generated report includes the pass rate and estimated token use for every case. Re-run `python evaluate.py` after changing the assistant or knowledge base.

## Guardrails and limitations

- The knowledge base is deliberately small; unsupported Python questions may be declined.
- Keyword-based safety checks are a lightweight demonstration, not a complete safety classifier.
- Similarity matching is intentionally simple and can make mistakes.
- Do not present this demo as a production security system.

## Repository contents

```text
.
├── app.py
├── assistant.py
├── data/
│   └── knowledge_base.json
├── eval/
│   ├── evaluation_set.json
│   └── evaluation_results.json
├── tests/
│   └── test_assistant.py
├── evaluate.py
└── requirements.txt
```

## Suggested GitHub repository description

A scoped Python learning assistant with guardrails, a scored evaluation set, and token-usage measurement.
