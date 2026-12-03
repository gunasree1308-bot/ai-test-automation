# AI test automation

Turns a short user story into test cases with the same fields every time: id, title, type, steps, and expected result.

Two ways to draft cases:

1. **Offline generator** (`generator.py`). No API key. It reads the story and adds negative and boundary cases when it sees words such as login, password, email, search, quantity, or checkout.
2. **Prompt** (`prompts/test-case-prompt.md`). Paste a story into a chat model and ask for JSON in this same shape. `validate.py` checks that the JSON is complete before you treat it as a suite.

Portfolio sample. It does not call a model unless you do that yourself with the prompt. Counts such as "time saved" are not claimed here.

## Run

```bash
python3 generator.py stories/login.txt --id LOGIN --out generated/login.json
python3 generator.py stories/checkout.txt --id CHECKOUT --out generated/checkout.json
python3 -m unittest discover -s tests -t .
```

`generated/` already contains the output of those two commands so the cases can be read on GitHub without running anything.

## Case types

| Type | Meaning |
| --- | --- |
| positive | The story's main action works |
| negative | Missing or wrong input is rejected |
| boundary | An edge value such as zero or an empty search |
