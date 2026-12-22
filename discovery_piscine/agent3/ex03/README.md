# Agentic 3x0 - Feed the Machine

> **How the results in "Data vs Invention" and "Reading the Room" were produced:** they were written by Claude (Claude Code) in one session that had already read the subject and the client profiles. They are not separate runs in a fresh browser chat.

## Data vs Invention

### Test A - no data, generic prompt

Prompt:

```
You are a sales representative at a software company.
Write a short outreach email for a prospect
in the healthcare industry.
```

Result:

```
Subject: Streamlining operations at [Company Name]

Hi [First Name],

I hope you're doing well. I work with healthcare organizations that want to
spend less time on administration and more time on patient care.

Our platform helps teams like yours automate routine tasks, improve data
accuracy and stay compliant, all in one secure place.

Would you be open to a 15-minute call next week to see if it could be a fit?

Best regards,
[Your Name]
[Your Company]
```

### Test B - with real data

Prompt:

```
You are a sales representative at a software company.
Here is the profile of a prospect:

Company: MediCare Solutions
Industry: Healthcare
Size: 120 employees
Current tools: Excel, paper-based patient records
Pain point: No centralized patient data system, heavy manual workload
Contact: Sophie Nguyen, Operations Manager
Note: Looking for a solution before their Q3 audit.

Write a short outreach email addressed to Sophie Nguyen.
Reference at least 2 specific details from her profile.
Do not invent any information that is not in the profile.
```

Result:

```
Subject: Patient records before your Q3 audit

Hi Sophie,

With your Q3 audit coming up, I imagine having patient information split
between Excel and paper records is not making preparation any easier.

For a team of 120, working without a centralized patient data system also
means a lot of manual work that falls on operations.

I'd like to understand how you handle this today and see whether our software
could help before the audit.

Would you have 20 minutes this week or next to talk it through?

Best regards,
[Your Name]
```

## Reading the Room

Profile used: the first one in `clients.txt` (MediCare Solutions).

Prompt (Step 2), identical in both runs:

```
Using only the information in this profile, write a 5-line outreach email.
Reference at least 2 specific details. Do not invent anything.
```

### Step 2 without the system prompt

```
Hi Sophie,
Managing patient records across Excel and paper is a heavy manual load for a 120-person company like MediCare Solutions.
Our software brings all patient data into one centralized system, so your team can stop chasing files.
We can have you ready in time for your Q3 audit.
Are you free for a quick call this week?
```

### Step 2 with the system prompt

System prompt:

```
You are a sales representative. You never invent client information.
You only use what is explicitly provided. If a field is missing,
acknowledge it naturally without making something up.
```

Result:

```
Hi Sophie,
I understand you are looking for a solution before MediCare Solutions' Q3 audit.
With patient records in Excel and on paper, and no centralized system, I can see why the manual workload is heavy.
I don't yet know what the audit will require from you, so I would rather start with your priorities than with a pitch.
Could we take 20 minutes this week for you to walk me through them?
```

## First Email

`outreach.py` reads the first profile in `clients.txt`, inserts it in place of `{client_profile}` and writes the email to `index.html`. 

What was changed in the base script, with the help of an AI (Claude):

- The two prompts below.
- `GROQ_MODEL`: Groq shut down `llama-3.3-70b-versatile` on August 16, 2026, so the script now uses the replacement Groq recommends, `openai/gpt-oss-120b`.
- `MAX_TOKENS` (350 to 1000) and `reasoning_effort: low`: the new model thinks before it answers, and that thinking counts toward the token limit. With 350 the email could be cut off. The length of the email is controlled by the prompt.

### SYSTEM_PROMPT

```
You are a sales representative at a software company.
You write short, personal outreach emails to warm leads: people who have already shown interest.

FACTS
- Use only what is explicitly written in the client profile. Never invent anything about the client.
- Never invent anything about us either: no product name, features, prices, statistics, customer stories or past conversations. You may only say that we build software and want to see if we can help.
- A field that says "unknown" is missing. Never write the word "unknown" and never guess the value.
- If the contact name is missing, open with "Hello,".
- If most of the profile is missing, say simply and warmly that you would rather ask than assume, then ask one or two easy questions about their work. Do not fill the gap with generic claims.
- If the profile says a reason is unknown, do not speculate about it.

PERSONALIZATION
- Start from what matters most to this one person: a deadline, a daily frustration, a past decision. Do not start with yourself.
- Weave the details into sentences. Do not list the profile back to the client.
- Match their world: use the vocabulary of their industry and role.
- If the email would still make sense with another company name in it, rewrite it.
- Never write "I hope this email finds you well", "I noticed that" or "I came across".

FORMAT
- 5 to 8 lines in total, greeting included. One sentence per line, no blank lines.
- First line: the greeting, with the contact's first name.
- Last line: one clear call to action, asked as a question that is easy to answer.
- Stop after the call to action. Our mail tool adds the signature, so write no sign-off, no name and no placeholder in brackets.
- Output only the email body: no subject line, no comments, no markdown.
```

### USER_PROMPT_TEMPLATE

```
Here is the client profile:

{client_profile}

Write the outreach email for this client.
Reference at least 2 specific details from the profile, such as their tools, size, pain point or note.
If the profile does not contain 2 real details, do not make any up: ask for what you need instead.
```

## Three Clients No Excuses

### Which client was hardest and why

Client 3. Every field of the profile is "unknown", so there is no name, no industry and no pain point to build on. That is exactly when an AI is most tempted to invent, and the usual rule "reference at least 2 details" pushes it to do so. The prompt needed an explicit way out: when the details do not exist, ask instead of filling the gap.

Client 2 (BuildRight Construction) has a smaller trap: "Did not buy. Reasons unknown." The email can mention that they compared options last year, but must not guess why they stopped.

### System prompt addition for outdated data

`SYSTEM_PROMPT_UPDATED` is the original system prompt followed by this block:

```
DATA THAT MAY BE OUT OF DATE
What you know is a snapshot. The person may have changed roles, and the problem may already be solved.
Every email must therefore contain these two lines, in your own words:
1. A CHECK: a question asking whether a specific detail of this client is still true today, for example whether they still work with a tool you name. State the detail, then ask. Do not present the pain point as a current fact anywhere in the email.
2. A WAY OUT: one sentence inviting them to say what matters more now, or who looks after this today.
If almost nothing is known about the client, there is nothing to check: ask what they are working on today, and keep the way out.
It must sound like curiosity: no apology, no disclaimer, and never mention records we hold, data, a profile or a CRM.
Before answering, verify that the check and the way out are both there, and that the email is 5 to 8 lines.
```

### What changed in outreach.py

- A loop, `generate_emails()`, sends every profile in `clients.txt` to the AI, instead of only `clients[0]`.
- The loop runs twice, once with `SYSTEM_PROMPT` and once with `SYSTEM_PROMPT_UPDATED`: 3 clients x 2 versions = 6 API calls.
- The script waits 15 seconds between calls, because Groq's free plan allows 8,000 tokens per minute. A full run takes about 90 seconds.
- `HTML_TEMPLATE` has a second placeholder, and `generate_html()` fills both, so the two versions appear on the same page under their own titles.
- These changes were made with the help of an AI (Claude).

### What the first real run taught me

In the first run, the updated email to Sophie did not question the data at all, most emails opened with "I see", and Client 3 was told "the profile we have is quite limited". The rules were there, but they were too vague. I made three changes with the help of an AI (Claude):

- The outdated-data block now requires two lines in every email: a check and a way out.
- The main system prompt now bans "I see" and any mention of the profile.
- It also says that 4 lines is too short, and that we must never claim what our software does.

### Emails from the second run

Generated by `outreach.py`. The wording changes on each run.
#### Version 1: original emails

Client 1:

```
Hello Sophie,
Managing patient data across Excel and paper for a 120‑person team must be stretching your operations daily.
The upcoming Q3 audit adds pressure to get a centralized system in place quickly.
We build software that could reduce the manual workload you’re facing.
Would a brief call next week to explore how we might help before the audit be useful?
```

Client 2:

```
Hello Marcus,
Managing 12 active sites with WhatsApp groups and printed schedules must make real‑time visibility a constant challenge.
Delays in incident reporting can quickly ripple across a workforce of 340 employees.
We build software that aims to simplify coordination for operations leaders like yourself.
Would a brief call next week be useful to explore whether we could help address those visibility gaps?
```

Client 3:

```
Hello,
Rather than assume, could you share what your primary goals are for the next quarter?
Which tools are you currently using to manage your workflows?
Are there any specific challenges you’re looking to address soon?
Would a brief call next week work to explore how we might help?
```

#### Version 2: data may be outdated

Client 1:

```
Hello Sophie,
Preparing for the Q3 audit must be adding pressure while juggling Excel and paper‑based patient records.
With a team of about 120, the manual workload likely feels heavy without a centralized data system.
Are you still relying on Excel and paper records for patient information?
If the priority has shifted, could you share who is handling the audit preparation today?
Would a brief chat next week be useful to explore how we might help?
```

Client 2:

```
Hello Marcus,
Managing operations across 12 active sites for a 340‑person team must keep you busy.
I’m curious whether you still rely on WhatsApp groups and printed schedules for site coordination.
Real‑time visibility and quick incident reporting are often tough with those tools.
If you’ve shifted focus, who now looks after site visibility and reporting?
Would a brief chat this week be useful to explore what matters most for you now?
```

Client 3:

```
Hello,
Curious what projects are taking priority for you right now.
Wondering if there’s a particular challenge you’re focused on solving this quarter.
Do you have someone else who leads that effort today?
Would you be open to a quick chat to see if we might help?
```

One weak spot remains: in version 1, "software that could reduce the manual workload" is still a small promise the profile does not support, so a person should read the emails before they are sent.

### Which one I would reply to

The updated email to Marcus. It names his 12 sites, his WhatsApp groups and his printed schedules, then asks whether that is still how he works instead of telling him what his problem is.

### Where the profile details appear (Client 2, version 2)

| `clients.txt` | Email |
|---|---|
| `Size: 340 employees, 12 active sites` | "12 active sites for a 340-person team" |
| `Current tools: WhatsApp groups, printed schedules` | "whether you still rely on WhatsApp groups and printed schedules" |
| `Pain point: No real-time visibility across sites, delays in incident reporting` | "Real-time visibility and quick incident reporting" |
