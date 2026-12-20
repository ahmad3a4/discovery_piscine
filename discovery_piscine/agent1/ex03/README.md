# Exercise 03 — Three Profiles, One Format

## Format Robustness

### Which candidate broke the format and what happened

Candidate 3 is the one that breaks the ex02 prompt: name, role, experience and skills are all "unknown". The ex02 prompt asks for skills and a verdict but never says what to do without data, so the AI has to decide alone: it can repeat "unknown", leave fields out, apologise or invent something.

### How I handled the incomplete profile

I added a "Missing data" section to the system prompt. It says that "unknown", empty or absent values count as missing, that the label stays and the value becomes "Not provided", and that a fully empty profile always gets the same verdict: "Incomplete profile, request more information before evaluation."

### How I adapted the system prompt for the prose version

The manager's message said that Legal does not allow labeled field names in official HR documents because of the data protection policy, so the same information had to be written as plain prose. It showed me that a requirement can change at the last minute, and that when the format lives in the system prompt I only need to rewrite that prompt, not the script or the candidate data.

The information and its order are the same: name and role, up to 3 skills, then the recommendation. I replaced the label template with three sentences in a fixed order, banned labels, bullet points, colons and line breaks, and rewrote the missing-data rule as full sentences. Only the system prompt changed; the user prompt template and the candidate data are identical.

## How to run

1. Put `GROQ_API_KEY=your_key_here` in a `.env` file in `agent1/` (never commit it).
2. Run `python3 profile.py` (6 API calls).
3. Open `index.html`: 3 labeled cards, then 3 prose cards.

The model settings were changed for the same reason as in ex02: Groq shut down the original model.
