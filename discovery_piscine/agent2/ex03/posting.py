"""
posting.py
----------
Base script for Agentic 2x0 - Two Minds, One Voice

This script:
  1. Loads your API key from the .env file
  2. Reads job briefs from jobs.txt
  3. Sends each brief to the AI with the combined prompts (English version)
  4. Sends each brief again, with its English posting, to get the Arabic version
  5. Injects both sections into index.html: English first, then Arabic

6 API calls in total (3 jobs x 2 languages).

Usage:
    python3 posting.py
"""

import html
import os
import re
import sys
import time

import json
import urllib.request
import urllib.error


# ============================================================
# Configuration
# ============================================================

GROQ_URL   = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"  # llama-3.3-70b-versatile was shut down by Groq on 2026-08-16
TEMPERATURE    = 0.5   # Balanced: consistent structure, some creative flexibility
MAX_TOKENS     = 1500  # Was 600: leaves room for the new model's reasoning

SCRIPT_DIR            = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE      = os.path.join(SCRIPT_DIR, "index.html")
HTML_ENGLISH_PLACEHOLDER = "<!-- ENGLISH_POSTINGS -->"
HTML_ARABIC_PLACEHOLDER  = "<!-- ARABIC_POSTINGS -->"
JOBS_FILE             = os.path.join(SCRIPT_DIR, "jobs.txt")
JOB_SEPARATOR         = "---"

HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Job Postings</title>
    <link rel="stylesheet" href="style.css">
    <style>
        .section-title { font-family: var(--font-serif); font-size: 1.5rem; margin-bottom: var(--space-md); }
        .language-section + .language-section { margin-top: var(--space-lg); }
        /* Arabic reads right to left, so the green border moves to the right */
        [dir="rtl"] .posting { border-left: 1px solid var(--color-rule); border-right: 5px solid var(--color-accent); }
        [dir="rtl"] .posting-number { letter-spacing: 0; font-size: 0.8rem; }
    </style>
</head>
<body>

    <header class="site-header">
        <div class="header-inner">
            <p class="publication-label">Communications</p>
            <h1 class="publication-name">We're Hiring</h1>
            <p class="publication-tagline">Come build something worth building.</p>
        </div>
    </header>

    <main class="container">
        <section class="language-section" lang="en" dir="ltr">
            <h2 class="section-title">English</h2>
            <div class="postings-list">
                <!-- ENGLISH_POSTINGS -->
            </div>
        </section>

        <section class="language-section" lang="ar" dir="rtl">
            <h2 class="section-title">العربية</h2>
            <div class="postings-list">
                <!-- ARABIC_POSTINGS -->
            </div>
        </section>
    </main>

    <footer class="site-footer">
        <p>Agentic 2x0 &mdash; Two Minds, One Voice &mdash; Discovery Piscine AI</p>
    </footer>

</body>
</html>
"""


# ============================================================
# Load .env
# ============================================================

def load_env() -> None:
    """Load key=value pairs from .env into os.environ."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    candidates = [
        os.path.join(script_dir, ".env"),
        os.path.join(parent_dir, ".env"),
    ]

    filepath = None
    for candidate in candidates:
        if os.path.exists(candidate):
            filepath = candidate
            break

    if filepath is None:
        print()
        print("  [ERROR] .env file not found.")
        print()
        print("  Create a file named '.env' in one of these folders:")
        print(f"    - {script_dir}/")
        print(f"    - {parent_dir}/")
        print()
        print("  Add this line inside it:")
        print()
        print("         GROQ_API_KEY=your_key_here")
        print()
        print("  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line_number, line in enumerate(f, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                print(f"  [WARNING] .env line {line_number} is not valid. Skipping.")
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    """Read and validate the Groq API key."""
    key = os.environ.get("GROQ_API_KEY", "").strip()

    if not key or key == "your_key_here":
        print()
        print("  [ERROR] GROQ_API_KEY is missing or still set to the placeholder.")
        print("  Open .env and set your real key.")
        print("  Get a free key at: https://console.groq.com")
        print("  Need help? Ask a member of the organisation.")
        print()
        sys.exit(1)

    return key


# ============================================================
# Groq API call
# ============================================================

def call_ai(system_prompt: str, user_prompt: str, retries: int = 3) -> str:
    """
    Send a system prompt and a user prompt to the AI via Groq.

    Note: temperature is set to 0.5 here — a balance between
    the creativity needed for engaging copy (higher temp)
    and the consistency needed for structured output (lower temp).

    6 calls in a row can hit Groq's per-minute limit (HTTP 429). In that case
    the function waits and tries again, so finished postings are not lost.
    """
    api_key = get_api_key()

    payload = json.dumps({
        "model":    GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user",   "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens":  MAX_TOKENS,
        "reasoning_effort": "low",  # gpt-oss models think before answering: keep it short
    }).encode("utf-8")

    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type":  "application/json",
            "User-Agent":    "python-urllib/3",
        },
    )

    print()
    print("  Sending your prompt to the AI...")

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data    = json.loads(resp.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        status = e.code
        body   = e.read().decode("utf-8")

        if status == 401:
            print()
            print("  [ERROR] Authentication failed (HTTP 401).")
            print("  Your API key is invalid or has been revoked.")
            print("  Go to https://console.groq.com and check your key.")
            print()
        elif status == 429 and retries > 0:
            try:
                wait = int(float(e.headers.get("retry-after", 60))) + 1
            except ValueError:
                wait = 60
            if wait <= 120:
                print(f"  Rate limit reached. Waiting {wait} seconds, then trying again...")
                time.sleep(wait)
                return call_ai(system_prompt, user_prompt, retries - 1)
            print()
            print(f"  [ERROR] Rate limit reached. Groq asks to wait {wait} seconds.")
            print("  Run the script again later.")
            print()
        elif status == 429:
            print()
            print("  [ERROR] Too many requests too quickly (HTTP 429).")
            print("  Wait 60 seconds and try again.")
            print()
        else:
            print()
            print(f"  [ERROR] Unexpected API response (HTTP {status}).")
            print(f"  Details: {body}")
            print()
            print("  If this keeps happening, ask a member of the organisation for help.")
            print()
        sys.exit(1)
    except OSError:
        print()
        print("  [ERROR] Could not connect to api.groq.com.")
        print("  Check your internet connection and try again.")
        print()
        sys.exit(1)

    print("  Response received.")
    print()

    return content


# ============================================================
# Read job briefs from file
# ============================================================

def load_jobs(filepath: str = JOBS_FILE) -> list:
    """
    Read job briefs from a text file.
    Briefs are separated by '---' on its own line.
    Returns a list of brief strings.
    """
    if not os.path.exists(filepath):
        print()
        print(f"  [ERROR] '{filepath}' not found.")
        print(f"  Make sure '{filepath}' is in the same folder as posting.py.")
        print(f"  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # Split only on '---' that stands alone on its own line; ignore comment lines
    raw_chunks = re.split(r'^---$', content, flags=re.MULTILINE)
    jobs = []
    for chunk in raw_chunks:
        clean_lines = [l for l in chunk.split('\n') if not l.strip().startswith('#')]
        clean = '\n'.join(clean_lines).strip()
        if clean:
            jobs.append(clean)

    if not jobs:
        print(f"  [ERROR] No job briefs found in '{filepath}'.")
        sys.exit(1)

    return jobs


# ============================================================
# Generate index.html
# ============================================================

def find_untranslated_lines(posting: str) -> list:
    """Return the labeled lines of an Arabic posting whose value has no Arabic letters."""
    labels = ("الفريق", "نوع العقد", "تاريخ البدء", "الراتب")
    untranslated = []
    for line in posting.split("\n"):
        label, _, value = line.strip().partition(":")
        if label.strip() in labels and not re.search("[\u0621-\u064A]", value):
            untranslated.append(line.strip())
    return untranslated


def format_postings(postings: list, label: str) -> str:
    """Turn a list of posting strings into HTML <div class='posting'> blocks."""
    html_postings = []
    for i, posting_content in enumerate(postings, start=1):
        # Skip blank lines and escape <, > and & so the text cannot break the page
        formatted_lines = "\n".join(
            f"            <p>{html.escape(line.strip(), quote=False)}</p>"
            for line in posting_content.split("\n") if line.strip()
        )
        html_postings.append(
            f'        <div class="posting">\n'
            f'            <div class="posting-number">{label} {i}</div>\n'
            f'{formatted_lines}\n'
            f'        </div>'
        )
    return "\n\n".join(html_postings)


def generate_html(english: list, arabic: list, html_file: str = HTML_OUTPUT_FILE) -> None:
    """
    Regenerate index.html from HTML_TEMPLATE with both language sections.
    Overwrites any existing file — safe to run multiple times.
    """
    page = HTML_TEMPLATE
    page = page.replace(HTML_ENGLISH_PLACEHOLDER, format_postings(english, "Position"))
    page = page.replace(HTML_ARABIC_PLACEHOLDER,  format_postings(arabic, "الوظيفة"))

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(page)

    print(f"  {len(english)} English + {len(arabic)} Arabic posting(s) written to '{html_file}'.")
    print(f"  Open '{html_file}' in your browser to see the results.")
    print()


# ============================================================
# YOUR PROMPTS -- edit only this section
# ============================================================
#
# Same three prompts as Exercise 02, plus two for the Arabic version:
#
# ARABIC_RULES       Added to the end of the system prompt for the Arabic
#                    calls only. All the English rules still apply.
#
# ARABIC_USER_PROMPT_TEMPLATE  Sends the brief AND the finished English
#                    posting, so both versions have the same content.
#
# SYSTEM_PROMPT      The rules the AI must follow: structure constraints
#                    from your HR SKILLS.md and your hierarchy instruction
#                    (which takes priority when style and structure conflict).
#
# STYLE_REFERENCE    Paste the most relevant part of your journalist
#                    SKILLS.md here — your bio, persona description, or
#                    the system prompt you used in the first project.
#                    This excerpt is added directly to the system prompt,
#                    giving the AI a concrete example to model from.
#
# USER_PROMPT_TEMPLATE  The actual request for each job brief.
#                    Like in the previous project, {job_brief} is replaced
#                    automatically with each brief at runtime.
#
# Reminder: temperature is 0.5 — balanced between style and structure.
#           You have 50 free API calls per day.
# ============================================================

SYSTEM_PROMPT = """
You are a communications specialist writing job postings for one company.
You turn one raw job brief into one posting that passes an ATS scan and makes people want to apply.

Respond using exactly this format, in this order:
[Exact position from the brief]: [hook of 8 words maximum]
[Company pitch: 2 sentences maximum]
TEAM: [team]
CONTRACT: [contract]
START: [start]
SALARY: [salary]
REQUIRED:
- [requirement]
NICE TO HAVE:
- [skill]
[Closing sentence: one sentence that gives a reason to apply now]

Structure rules:
- Write each label exactly as shown, in capital letters, followed by a colon.
- Put one requirement per line, and include every requirement from the brief.
- If the brief has no information for a label, leave that whole line out.
- Use only facts written in the brief. Never invent a company name, benefit, number or deadline.
- Plain text only: no Markdown, no asterisks, no HTML, no blank lines, no comments.

Style rules:
- The voice is funny, nerdy and enthusiastic, like the style reference below.
- Pitch sentence 1 speaks to the reader as "you" and shows one concrete moment of this job.
- Pitch sentence 2 uses the Note in the brief and follows this pattern: "We are [project], and you will [responsibility]." The reader owns the work, not "we".
- Put both pitch sentences on the same line.
- If the Note names no project, start sentence 2 with "You will". Never turn a requirement or a nice-to-have into a fact about the company.
- Use exactly one gaming or music reference per posting, in pitch sentence 1. The hook and the closing sentence have none.
- The hook says what is special about this job, using the Note in the brief. It must not fit any other job.
- Never use worn-out gaming phrases such as "level up", "boss battle", "boss level" or "next level".
- Copy the voice of the style reference, not its facts. Never mention its author, publication or biography.

Priority rule:
When style and structure conflict, structure always wins.
Style lives only in the hook, the pitch and the closing sentence. Every labeled line stays factual, with no jokes.
If a joke would break a limit or hide a fact, remove the joke.
"""

STYLE_REFERENCE = """
For the past 12 years I've been playing games and, more importantly, listening to them. I'm the guy who sits on the title screen for ten minutes because the menu music is too good to skip. I've let my character die on purpose just to hear the final boss theme loop one more time. My save files are half progress and half "I'm just vibing in this area."
"""

USER_PROMPT_TEMPLATE = """
Here is the job brief to turn into a posting:

{job_brief}

Apply the structure and style from your instructions.
The posting must feel like it was written by the same person as all the others.
"""


ARABIC_RULES = """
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

Here is a complete example for another job. Copy its pattern and its language, not its facts:
محلل بيانات (Data Analyst): حوّل الأرقام إلى قرارات واضحة
ستلاحق رقمًا غريبًا في جدول طويل كأنك تبحث عن غرفة سرية في لعبتك المفضلة. نحن نبني لوحات متابعة جديدة، وستكون مسؤولًا عن تصميمها.
الفريق: فريق البيانات، 3 محللين
نوع العقد: دوام كامل، هجين (3 أيام في المكتب أسبوعيًا)
تاريخ البدء: في أقرب وقت ممكن
الراتب: تنافسي، حسب الخبرة
المتطلبات:
- SQL أو Python
- معرفة أساسية بـ Excel
مهارات إضافية مفضلة:
- خبرة في Tableau
قدّم الآن، فاللوحة الأولى تنتظر لمستك.
"""

ARABIC_USER_PROMPT_TEMPLATE = """
Here is the original job brief:

{job_brief}

Here is the English posting that was published for it:

{english_posting}

Write the Arabic version of this posting, following your instructions.
It must feel like it was written by the same person, for the same company.
Every value after a label must be in Arabic. Never copy an English phrase from the posting.
"""


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()

    jobs = load_jobs()
    print(f"\n  Found {len(jobs)} job brief(s) in '{JOBS_FILE}'.")

    # Build the full system prompt combining rules and style reference
    full_system_prompt = SYSTEM_PROMPT.strip() + "\n\nStyle reference:\n" + STYLE_REFERENCE.strip()

    arabic_system_prompt = full_system_prompt + "\n\n" + ARABIC_RULES.strip()

    english_postings = []
    arabic_postings  = []
    for i, job in enumerate(jobs, start=1):
        print(f"  [English] Processing job {i}/{len(jobs)}...")
        english = call_ai(full_system_prompt, USER_PROMPT_TEMPLATE.format(job_brief=job))
        english_postings.append(english)

        print(f"  [Arabic]  Processing job {i}/{len(jobs)}...")
        user_prompt = ARABIC_USER_PROMPT_TEMPLATE.format(job_brief=job, english_posting=english)
        arabic = call_ai(arabic_system_prompt, user_prompt)

        # Check the result: if a value is still in English, ask one more time
        english_lines = find_untranslated_lines(arabic)
        if english_lines:
            print("  Some lines are still in English. Asking again...")
            arabic = call_ai(arabic_system_prompt, user_prompt
                             + "\nA first version left these lines in English:\n"
                             + "\n".join(english_lines)
                             + "\nWrite the whole posting again with every value in Arabic.")
            for line in find_untranslated_lines(arabic):
                print(f"  [WARNING] Still in English: {line}")
        arabic_postings.append(arabic)

    print()
    generate_html(english_postings, arabic_postings)
