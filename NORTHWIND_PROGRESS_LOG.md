# 📈 Northwind Progress Log

> **Source of truth.** This file is the master copy. The Confluence Progress Log page is a synced copy, written by Claude on "save progress" and at each end-of-week debrief, with Jira updated in the same pass. **Last updated:** 5 Dec 2026.

## Status

| Current week | Rank · XP | Next up |
| --- | --- | --- |
| Week 2 · "How much will this cost me?" (KAN-16), **Wed 2 – Tue 8 Dec**. Then 🧠 **Week 2.5 · "Stop paying per ticket"** (KAN-119), Wed 9 – Tue 15 Dec. | **Intern** · 62 XP | Finish Week 2 on Mon 7 + Tue 8 Dec (OpenRouter calls → cost sheet KAN-51, boss fight KAN-52 if not done) → **Fri 11 Dec: Week 2.5 starts**, fine-tuning (sign up for Hugging Face + check Colab before then) |

**Re-plan (5 Dec).** Dhanush wants to learn fine-tuning next week, so it moved up from Week 30 to a new **Week 2.5 · "Stop paying per ticket"** (KAN-119): Wed 9 – Tue 15 Dec, off Fri 11 – Sun 13. Week 3 onward moves **+1 week** (Week 3: Wed 16 – Tue 22 Dec). Week 30 becomes fine-tuning level 2 with FT0 as its baseline. **Rank targets:** Junior FDE 5 Jan · FDE 9 Feb · Senior FDE 27 Apr · Lead FDE 6 Jul · Principal 3 Aug 2027. Jira due dates, Roadmap and Mission Control updated to match. *Previous re-plan (29 Nov): Week 1 closed Sun 29 Nov; plan moved +2 weeks.*

## Rank ladder

| Rank | Reached by | Target date | Unlocks at Northwind | Status |
| --- | --- | --- | --- | --- |
| Intern | Week 1 | Oct 2026 | A sandbox and fake data | **Current** |
| Junior FDE | Week 5 (MP1 shipped) | 5 Jan 2027 | Customer Support | Locked |
| FDE | Week 10 (MP2 live) | 9 Feb 2027 | Operations' documents | Locked |
| Senior FDE | Week 21 (MP4 shipped) | 27 Apr 2027 | Finance and production systems | Locked |
| Lead FDE | Week 31 (P6 shipped) | 6 Jul 2027 | The air-gapped warehouse servers | Locked |
| Principal | Week 32 (panel won) | 3 Aug 2027 | The board | Locked |

## XP ledger

| Date | Week | For | XP | Total |
| --- | --- | --- | --- | --- |
| 22 Oct 2026 | 1 | Day 1 line to Daniel: why the old bot lied | +3 | 3 |
| 24 Oct 2026 | 1 | LLM basics quiz, 4/5 | +10 | 13 |
| 25 Oct 2026 | 1 | Accounts: Supabase, Vercel, OpenRouter | +2 | 15 |
| 25 Oct 2026 | 1 | Why order_id is text (half right) | +1 | 16 |
| 25 Oct 2026 | 1 | 500 tickets as CSV (+5); recovered a rejected push (+2) | +7 | 23 |
| 25 Oct 2026 | 1 | Boss fight: Daniel, C+ pass (10 − 4 for hints) | +6 | 29 |
| 25 Oct 2026 | 1 | GitHub for Jira connected (+2); asked "is the CSV good enough?" (+2) | +4 | 33 |
| 25 Oct 2026 | 1 | Generator v2 (+5); 500 rows in Supabase, avg 95 hrs verified in SQL (+5) | +10 | 43 |
| 29 Nov 2026 | 1 | Recap quiz 3/3 with hints (+3); read-only RLS proved with read + delete attack (+5); fixed env var name mismatch (+2); Vercel page live (+5); recovered rejected push with rebase (+2); READMEs shipped, text mostly Claude's (+2) | +19 | 62 |

## Weekly entries

### Week 1 · "Show me something by Friday" ✅ Done

Jira: KAN-2 · AWS exam on Thu 22 Oct morning: **passed**. No Northwind work before Thursday evening.

| When | Block | Status |
| --- | --- | --- |
| Thu 22, 6:30–7:40 pm | Karpathy video + 5 surprises. Said "nothing surprised", replaced by an LLM basics quiz (4/5, Sat 24). Missed question not yet reported. | Done |
| Fri 23 | Concept lesson; accounts + repo. Not done Friday; repo moved to Sat. | Slipped |
| Sat 24 evening | Repo skeleton (folders, venv), pushed as 0b7258b. | Done |
| Sun 25, 2:30 pm | Accounts: Supabase (Asia-Pacific, automatic RLS on), Vercel (Hobby), OpenRouter (no key yet). LangSmith and AWS deferred to weeks 7–8. | Done |
| Sun 25, 2:45–5:45 pm | Ticket generator v1 → v2 (category, urgency per category, created_at, first_response_hours, status) → CSV → Supabase. 500 rows; SQL avg first response 95 hrs. KAN-12 Done. | Done |
| Sun 25, 4:41 pm | Daniel boss fight: C+ pass. KAN-14 Done. | Done |
| Sun 25, 5:00 pm | GitHub for Jira connected (northwind-ai only). Commit messages now start with the ticket key. | Done |
| Sun 25, 5:45 pm | Debrief, log, Week 2 availability | Done |
| Sun 29 Nov | Recap quiz (3/3 with hints) · read-only RLS policy, verified by curl read + delete attack (`[]`) · ticket viewer live at [northwind-ai-web.vercel.app](https://northwind-ai-web.vercel.app) · `web/README.md` + root README (KAN-13). Closes Week 1. | Done |

**Wrap-up (25 Oct).** **Shipped:** ticket generator v2 + 500 tickets in Supabase (commits 6007067, 8d66280, 575fc99), data README, boss-fight write-up (d7357fc). **Boss fight:** C+ pass, North Star metric found: avg first response 4 days → under 24 hrs; dataset reproduces it (95 hrs). **Missed:** skipped every prediction prompt; boss-fight misses listed below. **Struggled with:** the generator code itself ("didn't understand it"): 15+ new Python ideas in one afternoon. **Energy:** 4/5. **Data gaps left on purpose:** order IDs not linked to an orders table (week 6, KAN-20); complaint text too clean (now fixed in Week 2.5 by generator v3, KAN-120).

**Wrap-up (29 Nov).** **Shipped:** read-only RLS policy "public can read tickets" (select, anon), web page on Vercel (ed8cf00), `web/README.md` (a633f07), root README live link + roadmap (bb408ee). **Learned:** RLS, publishable vs secret keys, HTTP verbs, XSS, rebase before push. **Struggled with:** terminal paste mechanics (heredoc, cut-off pastes), env var name mismatch, filename case (`readme.md`), push rejected after skipping `git pull --rebase`. All debugged. **Missed:** `textContent` vs `innerHTML`; several predictions skipped; README text drafted by Claude, not own words. **Story:** Kenji forwarded the live page; Daniel: "Finally, something that runs."

### Week 2 · "How much will this cost me?" 🔵 Now

Jira: KAN-16 · Build KAN-51 · Boss fight KAN-52 · **Wed 2 – Tue 8 Dec** (split week: off Wed 2, Thu 3, Mon 7, Tue 8).

| Day | Plan |
| --- | --- |
| Wed 2 Dec | **Learn:** 15-min explain-back (RLS, publishable key), then tokens, input vs output price, cost per answer, model landscape. Cost sheet by hand, no code. Finish sign-ups (KAN-11: OpenRouter key, LangSmith/Langfuse, AWS + $10 alert). |
| Thu 3 Dec | **Boss fight (KAN-52):** stakeholder map (spot the blocker) + the four status updates. |
| Mon 7 Dec | **Read code:** prompting basics, first OpenRouter call (predict, then run), one small Ollama model. |
| Tue 8 Dec | **Mission (KAN-51):** 3 models × 20 tickets → cost per 1,000 tickets for Helen, on a branch `KAN-51-cost-sheet` with a PR · end-of-week debrief. |

### Week 2.5 · "Stop paying per ticket" 🧠 Planned

Jira: KAN-119 · Build KAN-120 · Boss fight KAN-121 · **Wed 9 – Tue 15 Dec** (3-day block: off Fri 11, Sat 12, Sun 13). 🐢 Big jump: slow down. Before Fri: Hugging Face account + write token, Google account for Colab.

| Day | Plan |
| --- | --- |
| Fri 11 Dec | **Learn:** 15-min explain-back (Week 2 cost sheet), then how fine-tuning works: full vs LoRA vs QLoRA, when to fine-tune vs prompt vs RAG, chat templates, train/test split and leakage. Set up Colab + Hugging Face. Generator v3 (messier text, true labels, fixed seed) → 400 train / 100 test. |
| Sat 12 Dec | **Mission (KAN-120):** QLoRA fine-tune a 1–1.5B instruct model with Unsloth on Colab (predict the loss curve first). Before/after eval on the 100 test tickets. Export GGUF, run it in Ollama. Branch `KAN-120-ft-triage`. |
| Sun 13 Dec | Three-way race table (untuned vs tuned vs best Week 2 hosted model: accuracy, latency, cost per 1,000) · **boss fight (KAN-121):** "own vs rent" to Helen + Priya · `ft-triage/README.md` · end-of-week debrief. |

### 🏖️ 30 Oct – 14 Nov · Vacation

No study. Optional only: rewatch Karpathy or skim Anthropic's "Building effective agents" if you're bored on a flight.

## Shipped

| Date | What | Where |
| --- | --- | --- |
| 24 Oct 2026 | northwind-ai repo skeleton (folders, venv) | [github.com/dhanushf22r/northwind-ai](https://github.com/dhanushf22r/northwind-ai) |
| 25 Oct 2026 | Ticket generator v2 + 500 synthetic tickets (CSV) + data README | [northwind-ai/data](https://github.com/dhanushf22r/northwind-ai/tree/main/data) |
| 25 Oct 2026 | Supabase `tickets` table, 500 rows, RLS on, baseline 95 hrs | Supabase project northwind-ai |
| 29 Nov 2026 | Read-only RLS policy on `tickets` + ticket viewer page + READMEs (KAN-13) | [northwind-ai-web.vercel.app](https://northwind-ai-web.vercel.app) |

## Boss fights

| Week | Character | Win condition | Grade | XP | Secret found | Missed / practise |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Daniel | Get him to name one number | C+ (pass) | +6 | None. Hints: Helen and "the other number"; "not THIS part of it" on layoffs | Got the 9-day story wrong; no "by when?"; "right answers" unmeasured; ignored Helen. Practise: ask, then stop talking. |
| 2 | Stakeholder map | Spot the blocker before Claude says it | – | – | – | – |
| 2.5 | Helen + Priya | "Own vs rent": defend FT0 with numbers, name when renting still wins | – | – | – | – |

Full transcripts live in the repo at `consulting/boss-fights/wNN-name.md`.

## Self-ratings (1–5)

| Skill | 19 Oct | Wk 5 | Wk 10 | Wk 21 | Wk 32 |
| --- | --- | --- | --- | --- | --- |
| Python | 2 | | | | |
| APIs | 3 (fluent using, basic building) | | | | |
| LLMs | 0 (likely higher: Karpathy held no surprises) | | | | |
| Cloud | 2.5 (follows instructions) | | | | |
| Discovery | 2 | | | | |
| Specs | 2 | | | | |
| Pricing | 2 | | | | |

## Python Gym (FDE 35)

- Switched 29 Oct from LeetCode 75 to the **FDE 35** list (page: Python Gym: FDE 35): arrays/hashing, parsing/intervals/binary search, OOP and design, bits and linked lists, trees, graphs, plus 295 as an optional stretch.
- 1 problem per Workday, 30–45 min. Starts Mon 16 Nov. Runs in parallel, doesn't gate the FDE path.
- Target 35/35 by Thu 21 Jan 2027. Checkpoints: 9 by 1 Dec · 18 by 19 Dec · 26 by 3 Jan · 31 by 15 Jan · 35 by 21 Jan.
- Status: **0/35** (no Workday problems reported since 16 Nov; check at the W2 debrief). The 6 LeetCode 75 problems solved in Oct (#1–6 Array/String) aren't on the new list; kept as bonus reps.

## Trainer adjustments

- **Python:** guided builds, explain each line before writing it. Code typed by hand in week 1; AI coding tools from week 2 with review.
- **LLMs:** raise the bar on concept work (Karpathy held no surprises).
- **Discovery:** one-line hint card before boss fights until week 5.
- **Specs:** templates first, own versions from week 7.
- **Overruns:** ship the script/data first; UI can slip a day.
- **Big jumps:** slow down at weeks 2.5 (fine-tuning basics), 11 (RAG), 17 (LangGraph), 30 (fine-tuning level 2).
- **Terminal:** small paste mistakes (extra words, commas in mkdir), so paste output after each step.
- **Python pace (25 Oct):** the generator felt overwhelming. Max 3 new concepts per session; open each session with a 15-min explain-back (I explain 5 lines in my own words); prediction before every run is required, not optional. Goal is reading and changing code, not writing it from memory.
- **After breaks:** open the first week back with a recap quiz before new material.
- **Syntax (29 Nov):** don't memorise commands; learn the idea, copy the syntax from the Cheat Sheet (Confluence page 7700481), which Claude updates live during sessions. Long terminal pastes get cut off: for big file edits, Claude edits the file via folder access or I save in VS Code and check the tab's path. Predictions still skipped often; keep enforcing.

## Environment and schedule

- Repo: `~/Desktop/northwind-ai`, public, MIT. Each session: `cd` repo → `conda deactivate` → `source .venv/bin/activate` (Python 3.11.4).
- Time zone SGT. Shifts: fixed 14-day rotation from Mon 16 Nov 2026 (2 on, 2 off, 3 on, 2 off, 2 on, 3 off), marked as Workday in Google Calendar. No study on Workdays; study weeks run Wed–Tue (see How We Work). Flag swaps or overtime at the debrief. Avoid the 7:45–8:05 pm handover.
- Planned breaks: vacation 30 Oct – 14 Nov 2026.
- Chat deletion rule: only delete a chat after this log is updated and keepers are committed.
- Jira (29 Nov): each week story has exactly 2 subtasks, **Build** + **Boss fight** (KAN-51 to KAN-118; Week 1 uses KAN-13 and KAN-14). Week 2.5 (added 5 Dec): story KAN-119, Build KAN-120, Boss fight KAN-121. Commits show under each issue's Development activity; branches named `KAN-n-…` show in the panel.
