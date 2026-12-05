# Northwind Progress Log

> **Source of truth:** this file. Claude reads only this copy. The [Confluence Progress Log](https://dhanushpixel.atlassian.net/wiki/spaces/NWFDE/pages/622895/Progress+Log) is a synced copy, updated on save.

**Last updated:** Sun 29 Nov 2026

## Status

|                       |                                                                                                       |
| --------------------- | ----------------------------------------------------------------------------------------------------- |
| **Current week**      | 2 · "How much will this cost me?" (KAN-16). Starts **Wed 2 Dec**. Week 1 closed Sun 29 Nov             |
| **Rank · XP**         | Intern · **62 XP**                                                                                    |
| **Next up**           | Wed 2 Dec: 15-min explain-back (RLS + publishable key) → W2 Learn: tokens and cost per answer, cost sheet by hand → finish sign-ups (KAN-11) |
| **North Star metric** | Average first response time: **4 days → under 24 hours** (dataset baseline: 95 hrs)                   |

## Schedule

- **Time zone:** Singapore (SGT). Avoid the 7:45–8:05 pm handover.
- **Fixed 14-day shift rotation** from Mon 16 Nov (2 on, 2 off, 3 on, 2 off, 2 on, 3 off), marked "Workday" in Google Calendar. **No study on Workdays.**
- **Study weeks run Wed–Tue.** Split weeks (W2, 4 … 30, S1, S3) are off Wed, Thu, Mon, Tue; block weeks (W3, 5 … 31, S2, W32) are off Fri, Sat, Sun.
- **Re-plan (29 Nov):** Week 1 closed Sun 29 Nov instead of 15 Nov, and the 18–24 Nov Week 2 slot wasn't used, so the plan moves **+2 weeks**. **W2: Wed 2 – Tue 8 Dec** (off Wed 2, Thu 3, Mon 7, Tue 8). **W3: Wed 9 – Tue 15 Dec** (off Fri 11 – Sun 13).
- **Rank targets (29 Nov):** Junior FDE 29 Dec · FDE 2 Feb · Senior FDE 20 Apr · Lead FDE 29 Jun · Principal (board panel) 27 Jul 2027. Jira due dates shifted +1 week on 29 Nov to match (Jira was already 1 week later than the old log plan).
- Vacation 30 Oct – 14 Nov 2026: done (KAN-50 closed).
- Claude builds each week's Google Calendar blocks on off days only. I flag shift swaps or overtime at the end-of-week debrief.

## Week 1 · "Show me something by Friday" ✅ Done

| When            | What                                                                                      | Status   |
| --------------- | ----------------------------------------------------------------------------------------- | -------- |
| Thu 22 Oct      | Karpathy talk → LLM basics quiz, 4/5                                                      | ✅ Done  |
| Sat 24 Oct      | Repo skeleton (`0b7258b`)                                                                 | ✅ Done  |
| Sun 25 Oct      | Accounts: Supabase (Asia-Pacific, automatic RLS), Vercel (Hobby), OpenRouter (no key yet) | ✅ Done  |
| Sun 25 Oct      | Ticket generator v1 → v2 → CSV → Supabase (KAN-12)                                        | ✅ Done  |
| Sun 25 Oct      | Boss fight: Daniel, C+ pass (KAN-14)                                                      | ✅ Done  |
| Sun 25 Oct      | GitHub for Jira connected; debrief (KAN-15)                                               | ✅ Done  |
| Sun 29 Nov      | Recap quiz 3/3 (with hints) · read-only RLS · Vercel page live · READMEs (KAN-13)          | ✅ Done  |

**Wrap-up (25 Oct)**

- **Shipped:** ticket generator v2 and 500 tickets in Supabase, data README, boss-fight write-up.
- **Struggled with:** the generator code itself. 15+ new Python ideas in one afternoon.
- **Missed:** skipped every prediction prompt.
- **Energy:** 4/5.

**Wrap-up (29 Nov)**

- **Shipped:** read-only RLS policy `public can read tickets` (select, anon); ticket viewer at [northwind-ai-web.vercel.app](https://northwind-ai-web.vercel.app); `web/README.md` with the four headings; root README live link + roadmap.
- **Learned:** RLS, publishable vs secret keys, HTTP verbs, XSS (`textContent` vs `innerHTML`), rebase before push.
- **Struggled with:** terminal paste mechanics (heredoc, cut-off pastes), env var name mismatch, filename case (`readme.md`), push rejected after skipping `git pull --rebase`. All debugged.
- **Missed:** `textContent` vs `innerHTML`; several predictions skipped; README text drafted by Claude, not own words.

## Week 2 · "How much will this cost me?" (KAN-16) · Next

Build **KAN-51** · Boss fight **KAN-52**

| Day       | Plan                                                                                                   |
| --------- | ------------------------------------------------------------------------------------------------------ |
| Wed 2 Dec | **Learn:** 15-min explain-back (RLS, publishable key), then tokens, input vs output price, cost per answer, model landscape. Cost sheet by hand, no code. Finish sign-ups (KAN-11: OpenRouter key, LangSmith/Langfuse, AWS + $10 alert) |
| Thu 3 Dec | **Boss fight (KAN-52):** stakeholder map (spot the blocker) + the four status updates                    |
| Mon 7 Dec | **Read code:** prompting basics, first OpenRouter call (predict, then run), one small Ollama model      |
| Tue 8 Dec | **Mission (KAN-51):** 3 models × 20 tickets → cost per 1,000 tickets for Helen, on branch `KAN-51-cost-sheet` with a PR · end-of-week debrief |

Pending: exact daily start times (for calendar blocks); carry-over notes for KAN-17 (messy complaint text, week 3) and KAN-20 (orders dataset, week 6).

## Data

See [`data/README.md`](data/README.md) for the full schema.

- `tickets.csv`: 500 rows, `random.seed(42)`, reference date 25 Oct 2026 09:00.
- **Baseline:** 479 answered tickets, average first response **95 hrs (~4 days)**. 21 tickets still awaiting a reply, so the true figure is worse (survivorship bias).
- Verified in Supabase SQL: `select round(avg(first_response_hours)) from tickets;` → 95.
- Supabase `tickets` table: `ticket_id` primary key, RLS on, **one policy** `public can read tickets` (select, anon). Publishable key verified read-only: delete attempt returned `[]`.
- **Known gaps (on purpose):** order IDs not linked to an orders table (week 6); complaint text too clean (week 3).

## Shipped

| Date       | What                                         | Commits              |
| ---------- | -------------------------------------------- | -------------------- |
| Sat 24 Oct | Repo skeleton                                | `0b7258b`            |
| Sun 25 Oct | Ticket generator + 500 tickets               | `6007067`, `8d66280` |
| Sun 25 Oct | Generator v2 + data README                   | `575fc99`            |
| Sun 25 Oct | Boss-fight write-up                          | `d7357fc`            |
| Sun 25 Oct | Supabase `tickets` table, 500 rows           | —                    |
| Sun 29 Nov | Read-only RLS policy on `tickets`            | —                    |
| Sun 29 Nov | Ticket viewer page (`web/index.html`), Vercel | `ed8cf00`            |
| Sun 29 Nov | `web/README.md` + root README update         | `a633f07`, `bb408ee` |

## Boss fights

| Week | Character | Win condition              | Grade     | XP  | Missed / practise                                                                                                          |
| ---- | --------- | -------------------------- | --------- | --- | -------------------------------------------------------------------------------------------------------------------------- |
| 1    | Daniel    | Get him to name one number | C+ (pass) | +6  | Got the 9-day story wrong; no "by when?"; "right answers" unmeasured; ignored Helen. **Practise: ask, then stop talking.** |

Full write-ups: [`consulting/boss-fights/`](consulting/boss-fights/).

## XP since last save

| Date       | For                                                                                                   | XP  | Total |
| ---------- | ----------------------------------------------------------------------------------------------------- | --- | ----- |
| Sun 29 Nov | Recap quiz 3/3 with hints (+3); read-only RLS proved with read + delete attack (+5); fixed env var name mismatch (+2); Vercel page live (+5); recovered rejected push with rebase (+2); READMEs shipped, text mostly Claude's (+2) | +19 | 62 |

## Story state

- **NW-0001** is the Harbour Foods pallet shown "in Rotterdam" for 9 days. Kenji says it never left Leeds (open thread: how does he know?).
- The old bot answered in seconds and was **wrong**; the people took 9 days to fix it.
- Daniel wrote **"4 days → < 24 hrs"** under NEVER AGAIN.
- Daniel's 26 Oct demo slipped. On 29 Nov the ticket viewer went live; Kenji forwarded it and Daniel replied: **"Finally, something that runs."**
- **Open threads:** "There's another number the board will ask about. Probably with Helen." · Layoffs: "not THIS part of it, anyway." · Kenji: Sofia's team handles ~60 tickets a day "now. Before... well. Ask her."
- **Still unpinned:** the deadline for under 24 hrs; how "right answers" is measured.
- **Secrets uncovered:** none yet.

## Python Gym (FDE 35)

- Switched 29 Oct from LeetCode 75 to the **FDE 35** list (Confluence → Python Gym: FDE 35): arrays/hashing, parsing/intervals/binary search, OOP and design, bits and linked lists, trees, graphs, plus 295 as an optional stretch.
- Workday habit: 1 problem per Workday, 30–45 min. Started Mon 16 Nov. Runs in parallel, doesn't gate the FDE path.
- Target 35/35 by Thu 21 Jan 2027. Checkpoints: 9 by 1 Dec · 18 by 19 Dec · 26 by 3 Jan · 31 by 15 Jan · 35 by 21 Jan.
- Status: **0/35** (no Workday problems reported since 16 Nov; check at the W2 debrief). The 6 LeetCode 75 problems solved in Oct (#1–6 Array/String) aren't on the new list; kept as bonus reps.

## Self-ratings (1–5, 19 Oct 2026)

Python 2 · APIs 3 · LLMs 0 (likely higher) · Cloud 2.5 · Discovery 2 · Specs 2 · Pricing 2

## Trainer adjustments

- **Python pace (25 Oct):** max 3 new concepts per session; open each session with a 15-min explain-back; prediction before every run is required. Goal: read and change code, not write it from memory.
- **Python:** guided builds, explain each line first. AI coding tools from week 2, with review.
- **Git:** start of session `git pull --rebase`. With uncommitted changes: commit first, then pull, then push. Commit messages start with the Jira key: `KAN-<n> <what>`.
- **Terminal:** paste output after each step; use Tab completion to avoid typos.
- **Syntax (29 Nov):** don't memorise commands; learn the idea, copy the syntax from the [Cheat Sheet](https://dhanushpixel.atlassian.net/wiki/spaces/NWFDE/pages/7700481), which Claude updates live during sessions. Long terminal pastes get cut off: for big file edits, Claude edits the file via folder access, or I save in VS Code and check the tab's path. Predictions still skipped often; keep enforcing.
- **Discovery:** one-line hint card before boss fights until week 5.
- **Specs:** templates first, own versions from week 7.
- **Overruns:** ship the script/data first; UI can slip a day.
- **Big jumps:** slow down at weeks 11 (RAG), 17 (LangGraph), 30 (fine-tuning).
- **After breaks:** open with a recap quiz before new material.

## Records

- Repo: [github.com/dhanushf22r/northwind-ai](https://github.com/dhanushf22r/northwind-ai), local at `~/Desktop/northwind-ai`.
- Live page: [northwind-ai-web.vercel.app](https://northwind-ai-web.vercel.app) (Vercel project `northwind-ai-web`, root directory `web`).
- Each session: `cd` repo → `conda deactivate` → `source .venv/bin/activate` (Python 3.11.4).
- Jira project KAN (epics KAN-4..8 = acts; stories KAN-2, KAN-16..49 = weeks; KAN-50 = vacation). **Each week story has 2 subtasks: Build + Boss fight** (KAN-51 to KAN-118; Week 1 uses KAN-13 and KAN-14). Commits show under each issue's development activity; branches named `KAN-n-…` show in the panel.
- Cheat Sheet: Confluence → 📒 Cheat Sheet: Commands That Worked.
- End of session: "save progress" → Claude updates Confluence and Jira. Start of a new chat: "check progress".
- Chat deletion rule: only delete a chat after the log is updated and keepers are committed.
