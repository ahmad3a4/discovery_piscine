# SKILLS.md — Communications

## Persona Combination

**What worked, what conflicted, how Test C compares (3 sentences):**
The HR fields kept the facts short and easy to find, and the journalist voice made the job sound fun and human. They conflicted because the journalist wants jokes everywhere, so in Test C jokes ended up inside the TEAM and CONTRACT fields, which should be purely factual. Test C is much shorter and easier to scan than Test B, which was very long and even talked about Ahmad's own 12 years of gaming, and it is more inviting than Test A, which reads like an internal note and lists what is missing from the brief.

**Which instruction the AI prioritized in Test C (1 sentence):**
It prioritized the structure: every field is there in the right order, and the style only got the space left inside the fields.

---

## Instruction Hierarchy

**What changed and why hierarchy matters (2 sentences):**
In Step 1 the AI respected both constraints but chose the layout alone, with the hook first, the job title on line 2 and its own labels, while in Step 2 the exact job title came first and every fact got the label I asked for. Making the hierarchy explicit matters because without it a good result depends on what the AI decides that day, and with it I decide what comes first.

**Which instruction takes priority in a job posting, and why (1 sentence):**
Structure should take priority, because a posting that the ATS cannot read or that hides the requirements fails even if it is well written, while style still has the opening and closing lines to convince people.

---

## First Posting

**Why I chose that specific excerpt as style reference (1 sentence):**
I chose this paragraph from my persona test because it shows the voice in action, with short confessions, very specific details and a joke at the end, while my bio only describes it.

**How the style reference changed the output (2 sentences):**
In Test C, where I only described the style, the AI used general gaming phrases such as "press Start", but with the style reference my first run opened with a small, concrete scene, "debugging a streaming API while the server hums like a synthwave track", which is closer to the detailed moments in my excerpt. It did not fix everything, because the hook was still a gaming cliché ("like a boss battle"), so I also had to ban those phrases in the system prompt.

---

## Publish It

**What surprised me about how the AI handled the language change (2 sentences):**
The structure held and the jokes carried over, but in my first run the values after the Arabic labels stayed in English, for example "تاريخ البدء: ASAP". It surprised me because I thought "write in Arabic" was enough, but even a rule with short examples did not fix it completely, so I gave the AI one full Arabic posting to imitate.

**3 tips for consistent content across different inputs:**
1. **Say which rule wins.** Without a priority, the AI put its hook before the job title and invented its own labels, and when I said that structure comes first, the title moved to the front and every label was the one I asked for.
2. **Give style its own place.** In Test C jokes landed inside the TEAM and CONTRACT fields, so now my prompt says that style lives only in the hook, the pitch and the closing sentence.
3. **Fix the pattern, not the content.** Tell the AI what each sentence must do ("sentence 1 shows one concrete moment of this job") and show it a real example of the voice, so a developer, a designer and a manager can get different postings that sound like the same person.
