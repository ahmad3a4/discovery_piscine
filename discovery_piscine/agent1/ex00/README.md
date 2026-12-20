# Exercise 00 — Two Layers, One AI

## System Prompt Observations

> **TODO before submitting:** the sample results below were written by Claude while
> preparing this file. They are not a recorded run. Run the tests in your own AI tool,
> paste your real results over them, and delete this note.

### Test A — everything in one message

Message sent:

```text
You are an HR recruiter. Summarize this candidate:
Name: Alice Martin. 5 years in marketing.
Skills: SEO, copywriting, project management.
```

Result (sample):

```text
**Candidate Summary: Alice Martin**

Alice Martin is a marketing professional with 5 years of experience.

**Key strengths:**
- SEO
- Copywriting
- Project management

**Overall impression:** Alice combines creative and organisational skills, which could suit a content or digital marketing role.

Would you like me to suggest some interview questions?
```

### Test B — system prompt, then user message

System prompt:

```text
You are an HR recruiter at a tech company that uses ATS software.
You write concise, structured candidate summaries.
Respond in plain text, 3 sentences maximum.
Never add greetings, opinions, or extra commentary.
```

User message:

```text
Name: Alice Martin. 5 years in marketing.
Skills: SEO, copywriting, project management.
Write a summary.
```

Result (sample):

```text
Alice Martin has 5 years of experience in marketing. Her skills include SEO, copywriting and project management.
```

### What changed

- Test A does not mention length, format or tone, so the AI is free to add headings, an opinion and a closing question.
- Test B limits the answer to 3 plain sentences and bans greetings and opinions, so only the facts remain.
- **3 repeats of each test:** TODO: send the same message 3 times in each conversation and write here what stayed the same and what changed.
