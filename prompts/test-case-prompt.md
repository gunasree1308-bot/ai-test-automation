# Test-case prompt

Use this when you want a chat model to draft cases. The offline generator in `generator.py` does not need this file.

Paste the block below, then paste the user story under it.

```
You are writing functional test cases for a QA reviewer.

Return a JSON array only. Each object must have:
- id: string, unique, like TC-LOGIN-01
- title: short string
- type: one of positive, negative, boundary
- steps: array of strings, at least one step
- expected: string, the result a tester can observe

Cover the happy path and the failures the story mentions.
Do not invent a pass/fail status. Do not include prose outside the JSON.
```
