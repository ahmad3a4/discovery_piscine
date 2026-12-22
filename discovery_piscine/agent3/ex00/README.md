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
