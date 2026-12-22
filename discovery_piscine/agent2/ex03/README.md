# Exercise 03: Publish It

## Publish It

### Which job was hardest to adapt to my combined style, and why

Head of Customer Success. It is a senior, strategic role, so jokes that suit a Backend Developer can make it sound less serious. It also has the longest list of requirements, including two languages and 5+ years of experience, which leaves the least room for style. That is why my prompt allows exactly one gaming or music reference per posting and keeps every labeled line free of jokes.

### What I changed in my system prompt to add the language version

The English rules stay the same in both languages. For the Arabic calls, the script adds this block to the end of the system prompt, so the structure, voice and priority rule do not change:

```text
Language version:
You now write the Arabic version of a posting that already exists in English.
All the rules above still apply: same order, same limits, same voice, structure first.

- Write in clear Modern Standard Arabic that sounds natural and lively, not like a legal notice.
- Keep every fact from the English posting. Add nothing and remove nothing.
- Adapt the jokes so they are funny in Arabic. Do not translate them word for word.
- On the first line, translate the position and keep the English position in parentheses: [Arabic position] ([English position]): [hook]
- In pitch sentence 2, the company speaks as "we" and the reader owns the work, as in English.
- Replace the English labels with exactly these labels:
  TEAM = الفريق
  CONTRACT = نوع العقد
  START = تاريخ البدء
  SALARY = الراتب
  REQUIRED = المتطلبات
  NICE TO HAVE = مهارات إضافية مفضلة
- Translate everything after the labels too, including every requirement. Examples:
  Full-time, hybrid (2 days on-site per week) = دوام كامل، هجين (يومان في المكتب أسبوعيًا)
  ASAP = في أقرب وقت ممكن
  Q3 = الربع الثالث
  basic knowledge of Docker = معرفة أساسية بـ Docker
- Translate technical terms by meaning, not word by word: data pipeline = نظام معالجة البيانات
- Only the position in parentheses and tool or technology names stay in Latin letters, such as Python, Docker, Figma, CRM and B2B SaaS.
- Write only the Arabic posting, with no English version and no comments.
```

I also changed the user prompt for Arabic: it contains the job brief and the finished English posting. If the AI only received the brief, it would write a new posting instead of the same one in Arabic.

### What I fixed after the first run

- **Arabic values stayed in English** ("تاريخ البدء: ASAP"). My prompt only translated the labels, so I added a rule and examples for the values.
- **All 3 hooks were almost the same joke** ("like a boss battle", "like a boss level"). The same voice does not mean the same joke, so I banned those phrases and asked for a hook that fits only that job.
- **The pitch gave the work to the company** ("We will own a significant part of the data pipeline"), but in the brief the new person owns it. I replaced the instruction with a sentence pattern.

### What I changed in `posting.py`

- The main block loops through all 3 jobs and makes 2 calls for each one: English, then Arabic.
- `HTML_TEMPLATE` has two sections. The Arabic one uses `dir="rtl"` because Arabic reads from right to left.
- If Groq answers "too many requests" (HTTP 429), the script waits and tries again instead of stopping halfway.
- I used AI to help me with these changes.

## How to run

1. Put `GROQ_API_KEY=your_key_here` in a `.env` file in `agent2/` (never commit it).
2. Run `python3 posting.py` (6 API calls).
3. Open `index.html`: 3 English postings, then the same 3 in Arabic.
