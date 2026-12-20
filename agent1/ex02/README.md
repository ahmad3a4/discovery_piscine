# Exercise 02 — First Card in Code

## User Prompt Template

`USER_PROMPT` in `article.py` is one fixed text written for one request, while `USER_PROMPT_TEMPLATE` contains the `{candidate_profile}` placeholder, which the script replaces with a real profile before each request. This matters because the same instructions can process 1 or 47 candidates without being rewritten, so only the data changes and the format stays the same.

## How to run

1. Put `GROQ_API_KEY=your_key_here` in a `.env` file in `agent1/` (never commit it).
2. Run `python3 profile.py`.
3. Open `index.html` in a browser.

## Change to the base script

Groq shut down `llama-3.3-70b-versatile` on 16 August 2026, so `GROQ_MODEL` is now `openai/gpt-oss-120b`, the replacement Groq recommends. This model reasons before it answers, so I also raised `MAX_TOKENS` to 1500 and set `reasoning_effort` to `low`.

## Format Tests

> **TODO before submitting:** the sample results below were written by Claude while
> preparing this file. They are not a recorded run. Run the tests in your own AI tool,
> paste your real results over them, and delete this note.

Profile used for all 3 tests:

```text
Name: Sophie Bernard
Experience: 3 years as customer support manager
Skills: conflict resolution, CRM tools, English (fluent)
Education: Bachelor in Business Administration
```

### Format A — Labeled fields

System prompt:

```text
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.
```

Result (sample):

```text
PROFILE: Sophie Bernard is a customer support manager with 3 years of experience and a Bachelor in Business Administration.
STRENGTHS: She offers conflict resolution, experience with CRM tools and fluent English.
WATCH OUT: The profile does not mention team size or which CRM tools she has used.
```

### Format B — Bullet list

System prompt:

```text
You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.
```

Result (sample):

```text
- Sophie Bernard has 3 years of experience as a customer support manager.
- She is skilled in conflict resolution and CRM tools.
- She speaks fluent English.
- She holds a Bachelor in Business Administration.
```

### Format C — One-line verdict

System prompt:

```text
You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason.
```

Result (sample):

```text
SHORTLIST: Sophie Bernard has 3 years of customer support management experience backed by conflict resolution, CRM and fluent English skills.
```

### Recommendation

I recommend Format A because every summary has the same three field names in the same order, so an ATS can extract them and the committee can compare candidates quickly. Format B has no names to tell the bullets apart, and Format C is fast to read but hides most of the information behind the decision.
