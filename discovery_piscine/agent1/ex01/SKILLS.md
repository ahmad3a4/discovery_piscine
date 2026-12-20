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
