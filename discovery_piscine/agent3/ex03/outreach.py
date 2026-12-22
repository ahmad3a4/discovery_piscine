"""
outreach.py
--------
Base script for Agentic 3x0 - Feed the Machine

This script:
  1. Loads your API key from the .env file
  2. Reads client profiles from clients.txt
  3. Sends each profile to the AI with your prompts
  4. Generates index.html with the generated emails

Unlike the previous scripts, this one passes real external data
to the AI automatically. You do not type context by hand.

Your only task: fill in the two sections marked below.
Do not modify anything else unless you know what you are doing.

Usage:
    python3 outreach.py
"""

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
GROQ_MODEL = "openai/gpt-oss-120b"   # llama-3.3-70b-versatile was shut down on 2026-08-16
TEMPERATURE    = 0.4   # Low enough for consistent tone, enough for natural writing
MAX_TOKENS     = 1000  # Includes the model's reasoning; the prompt keeps emails to 5-8 lines
PAUSE_SECONDS  = 15    # Groq's free plan allows 8,000 tokens per minute

SCRIPT_DIR              = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE        = os.path.join(SCRIPT_DIR, "index.html")
HTML_EMAILS_PLACEHOLDER = "<!-- CLIENT_EMAILS -->"
HTML_UPDATED_PLACEHOLDER = "<!-- CLIENT_EMAILS_UPDATED -->"
CLIENTS_FILE            = os.path.join(SCRIPT_DIR, "clients.txt")


# ============================================================
# HTML template
# ============================================================

HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Outreach Emails</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <header class="site-header">
        <div class="header-inner">
            <p class="publication-label">Sales Outreach</p>
            <h1 class="publication-name">Prospect Emails</h1>
            <p class="publication-tagline">Data-driven. Personal. Actually sent.</p>
        </div>
    </header>

    <main class="container">
        <h2 class="section-title">Version 1: original emails</h2>
        <div class="emails-list">
            <!-- CLIENT_EMAILS -->
        </div>

        <h2 class="section-title">Version 2: data may be outdated</h2>
        <div class="emails-list">
            <!-- CLIENT_EMAILS_UPDATED -->
        </div>
    </main>

    <footer class="site-footer">
        <p>Agentic 3x0 &mdash; Feed the Machine &mdash; Discovery Piscine AI</p>
    </footer>

    <script>
        const list = document.querySelector(".emails-list");
        if (list && list.children.length === 0) {
            list.innerHTML = '<p class="empty-state">Run outreach.py to see outreach emails here.</p>';
        }
    </script>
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

def call_ai(system_prompt: str, user_prompt: str) -> str:
    """
    Send a system prompt and a user prompt to the AI via Groq.
    Returns the response as a plain string.

    Temperature is intentionally low here (0.4).
    Sales emails need a consistent, professional tone.
    Creativity is less important than reliability.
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
        "reasoning_effort": "low",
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
# Read client profiles from file
# ============================================================

def load_clients(filepath: str = CLIENTS_FILE) -> list:
    """
    Read client profiles from a text file.
    Profiles are separated by '---' on its own line.
    Returns a list of profile strings.
    """
    if not os.path.exists(filepath):
        print()
        print(f"  [ERROR] '{filepath}' not found.")
        print(f"  Make sure '{filepath}' is in the same folder as outreach.py.")
        print("  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    raw_chunks = re.split(r'^---$', content, flags=re.MULTILINE)
    clients = []
    for chunk in raw_chunks:
        clean_lines = [l for l in chunk.split('\n') if not l.strip().startswith('#')]
        clean = '\n'.join(clean_lines).strip()
        if clean:
            clients.append(clean)

    if not clients:
        print(f"  [ERROR] No client profiles found in '{filepath}'.")
        sys.exit(1)

    return clients


# ============================================================
# Generate index.html
# ============================================================

def build_cards(emails: list) -> str:
    """Turn a list of emails into HTML cards, one per client."""
    html_emails = []
    for i, email_content in enumerate(emails, start=1):
        lines = email_content.split("\n")
        formatted_lines = "\n".join(
            f"            <p>{line.strip()}</p>" if line.strip() else "            <br>"
            for line in lines
        )
        html_emails.append(
            f'        <div class="email-card">\n'
            f'            <div class="email-number">Client {i}</div>\n'
            f'{formatted_lines}\n'
            f'        </div>'
        )

    return "\n\n".join(html_emails)


def generate_html(emails: list, updated_emails: list,
                  html_file: str = HTML_OUTPUT_FILE) -> None:
    """
    Generate index.html from the embedded template with both versions:
    the original emails, then the ones that handle outdated data.
    The file is regenerated from scratch on each run.
    """
    html = HTML_TEMPLATE.replace(HTML_EMAILS_PLACEHOLDER, build_cards(emails))
    html = html.replace(HTML_UPDATED_PLACEHOLDER, build_cards(updated_emails))

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"  {len(emails) + len(updated_emails)} email(s) written to '{html_file}'.")
    print(f"  Open '{html_file}' in your browser to see the results.")
    print()


# ============================================================
# YOUR PROMPTS -- edit only this section
# ============================================================
#
# SYSTEM_PROMPT         Your sales persona and the rules the AI must follow.
#                       Include the "never invent data" constraint here.
#
# USER_PROMPT_TEMPLATE  The request template for each client.
#                       {client_profile} is replaced automatically
#                       with the actual profile text from clients.txt.
#
# Reminder: temperature is 0.4 — consistent and professional.
#           You have 50 free API calls per day.
#           3 clients = 3 API calls. Write your prompts carefully.
# ============================================================

SYSTEM_PROMPT = """
You are a sales representative at a software company.
You write short, personal outreach emails to warm leads: people who have already shown interest.

FACTS
- Use only what is explicitly written in the client profile. Never invent anything about the client.
- Never invent anything about us either: no product name, features, prices, statistics, customer stories or past conversations. You may only say that we build software and want to see if we can help: never say what the software does or would improve.
- A field that says "unknown" is missing. Never write the word "unknown" and never guess the value.
- If the contact name is missing, open with "Hello,".
- If most of the profile is missing, say simply and warmly that you would rather ask than assume, then ask one or two easy questions about their work. Do not fill the gap with generic claims.
- Never mention the profile or how much we know, and never write "you mentioned": the client has not told us anything directly.
- If the profile says a reason is unknown, do not speculate about it.

PERSONALIZATION
- Start from what matters most to this one person: a deadline, a daily frustration, a past decision. Do not start with yourself.
- Weave the details into sentences. Do not list the profile back to the client.
- Match their world: use the vocabulary of their industry and role.
- If the email would still make sense with another company name in it, rewrite it.
- Never write "I hope this email finds you well", "I see", "I noticed" or "I came across". The first sentence after the greeting is about the client's situation and does not start with "I".

FORMAT
- 5 to 8 lines in total, greeting included. Count them: 4 lines is too short. One sentence per line, no blank lines.
- First line: the greeting, with the contact's first name.
- Last line: one clear call to action, asked as a question that is easy to answer.
- Stop after the call to action. Our mail tool adds the signature, so write no sign-off, no name and no placeholder in brackets.
- Output only the email body: no subject line, no comments, no markdown.
"""

# Added after a prospect replied that our data was out of date.
OUTDATED_DATA_RULES = """
DATA THAT MAY BE OUT OF DATE
What you know is a snapshot. The person may have changed roles, and the problem may already be solved.
Every email must therefore contain these two lines, in your own words:
1. A CHECK: a question asking whether a specific detail of this client is still true today, for example whether they still work with a tool you name. State the detail, then ask. Do not present the pain point as a current fact anywhere in the email.
2. A WAY OUT: one sentence inviting them to say what matters more now, or who looks after this today.
If almost nothing is known about the client, there is nothing to check: ask what they are working on today, and keep the way out.
It must sound like curiosity: no apology, no disclaimer, and never mention records we hold, data, a profile or a CRM.
Before answering, verify that the check and the way out are both there, and that the email is 5 to 8 lines.
"""

SYSTEM_PROMPT_UPDATED = SYSTEM_PROMPT + OUTDATED_DATA_RULES

USER_PROMPT_TEMPLATE = """
Here is the client profile:

{client_profile}

Write the outreach email for this client.
Reference at least 2 specific details from the profile, such as their tools, size, pain point or note.
If the profile does not contain 2 real details, do not make any up: ask for what you need instead.
"""


# ============================================================
# Run
# ============================================================

def generate_emails(clients: list, system_prompt: str) -> list:
    """Write one email per client with the given system prompt."""
    emails = []
    for client in clients:
        if emails:
            time.sleep(PAUSE_SECONDS)
        user_prompt = USER_PROMPT_TEMPLATE.format(client_profile=client)
        emails.append(call_ai(system_prompt, user_prompt))
    return emails


if __name__ == "__main__":
    load_env()

    clients = load_clients()
    print(f"\n  Found {len(clients)} client profile(s) in '{CLIENTS_FILE}'.")

    # 3 clients x 2 versions = 6 API calls, spaced out: about 90 seconds.
    original_emails = generate_emails(clients, SYSTEM_PROMPT)
    time.sleep(PAUSE_SECONDS)
    updated_emails = generate_emails(clients, SYSTEM_PROMPT_UPDATED)
    generate_html(original_emails, updated_emails)
