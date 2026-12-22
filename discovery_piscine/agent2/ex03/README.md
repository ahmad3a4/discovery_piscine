# Exercise 03: Publish It

## Publish It

### Which job was hardest to adapt to my combined style, and why

Head of Customer Success. It is a senior, strategic role, so jokes that suit a Backend Developer can make it sound less serious. It also has the longest list of requirements, including two languages and 5+ years of experience, which leaves the least room for style. That is why my prompt allows exactly one gaming or music reference per posting and keeps every labeled line free of jokes.

### What I changed in my system prompt to add the language version

I did not touch the English system prompt. For the Arabic calls, the script adds this block to the end of it, so the structure, voice and priority rule stay the same:

```text
Language version:
You now write the Arabic version of a posting that already exists in English.
All the rules above still apply: same order, same limits, same voice, structure first.

- Write in clear Modern Standard Arabic that sounds natural and lively, not like a legal notice.
- Keep every fact from the English posting. Add nothing and remove nothing.
- Adapt the jokes so they are funny in Arabic. Do not translate them word for word.
- On the first line, translate the position and keep the English position in parentheses: [Arabic position] ([English position]): [hook]
- Pitch sentence 2 speaks as the company ("we"), as in English.
- Replace the English labels with exactly these labels:
  TEAM = الفريق
  CONTRACT = نوع العقد
  START = تاريخ البدء
  SALARY = الراتب
  REQUIRED = المتطلبات
  NICE TO HAVE = مهارات إضافية مفضلة
- Keep tool and technology names in Latin letters, such as Python, Docker, Figma, CRM and B2B SaaS.
- Write only the Arabic posting, with no English version and no comments.
```

I also changed the user prompt for Arabic: it contains the job brief and the finished English posting. If the AI only received the brief, it would write a new posting instead of the same one in Arabic.

### What I changed in `posting.py`

- The main block loops through all 3 jobs and makes 2 calls for each one: English, then Arabic.
- `HTML_TEMPLATE` has two sections. The Arabic one uses `dir="rtl"` because Arabic reads from right to left.
- If Groq answers "too many requests" (HTTP 429), the script waits and tries again instead of stopping halfway.
- I used AI to help me with these changes.

## How to run

1. Put `GROQ_API_KEY=your_key_here` in a `.env` file in `agent2/` (never commit it).
2. Run `python3 posting.py` (6 API calls).
3. Open `index.html`: 3 English postings, then the same 3 in Arabic.
