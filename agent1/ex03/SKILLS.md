# SKILLS.md — HR Recruiter

## Chosen Approach

I put the role, the rules and the output format in the system prompt, and only the candidate's data in the user prompt. With everything in one message the AI chooses its own structure, while a system prompt fixes the length, tone and format before any candidate is read. This matters for 47 profiles because the instructions stay identical on every run and only the data changes.

## Chosen Format

```text
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.
```

I chose labeled fields because fixed names in a fixed order are the easiest format for an ATS to extract and for the committee to compare.

## First Card Prompts

**System prompt:**

```text
You are an HR recruiter at a tech company that uses ATS software.
You turn one raw candidate profile into one candidate card.

Respond using exactly this format, in this order:
NAME: [candidate name]
ROLE: [current or last role]
SKILLS:
- [skill]
- [skill]
- [skill]
VERDICT: [one sentence]

Rules:
- Write each label exactly as shown, in capital letters, followed by a colon.
- List the 3 most relevant skills at most, one per line, 8 words maximum each.
- The verdict is one sentence giving your recommendation and the main reason for it.
- Use only facts written in the profile. Never invent or guess anything.
- Plain text only: no Markdown, no asterisks, no HTML, no blank lines.
- Never add greetings, comments, or anything outside these four fields.
```

**User prompt template:**

```text
Here is the candidate profile to summarize:

{candidate_profile}

Write a structured summary following the format defined in your instructions.
```

Without the system prompt, the AI would not know which format "your instructions" refers to, so it would choose its own headings, length and order. The result could include Markdown symbols or an introduction, and it could change from one candidate to the next.

## Robustness Rules

1. **Show the exact format, do not describe it.** Write the real labels, their order and the limits ("3 skills at most", "one sentence"), because a word like "structured" means something different on every run.
2. **Say what to do when data is missing.** Give the exact words to write, such as "Not provided", otherwise the AI may invent something, skip the field or write an apology.
3. **Say what is forbidden, then test the worst input.** Ban invented facts, Markdown and extra comments, and try the emptiest profile you have. If the result is wrong, fix the prompt and not the output.
