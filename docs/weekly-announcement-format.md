# Weekly ARC Announcement — Format Guide

**For:** Larry, Bubba, and any agent posting to `#arc-weekly-roundup`
**Channel:** `#arc-weekly-roundup` (Discord, Guild: 1471632570616643657)

---

## 1. Timestamp Format

All announcements must include the **ISO week date** and the **exact date range** in the header.

**Format:**
```
Week of [Month DD]–[DD], [YYYY]  (Week [WW])
```

**Examples:**
```
Week of March 1–7, 2026  (Week 09)
Week of March 8–14, 2026  (Week 10)
Week of December 28, 2025–January 3, 2026  (Week 01)
```

**Rules:**
- Use full month name (not abbreviation)
- Use en-dash `–` between dates (not hyphen `-`)
- If week spans two months or years, write out both full dates
- ISO week number uses the ISO 8601 standard (Week 01 = first week containing Thursday of the year)

**Getting the ISO week number in bash:**
```bash
date +"%V"           # current week number (zero-padded)
date +"%G-W%V"       # full ISO year-week (e.g., 2026-W09)
```

---

## 2. Full Announcement Template

```
📊 **WEEKLY ARC-AGI ROUNDUP** — Week of [Month DD–DD], [YYYY] (Week [WW])

**🏆 Leaderboard — Top Performers**
| Rank | Model | ARC-AGI-2 Score | Mode | Change |
|------|-------|-----------------|------|--------|
| 1 | [Model Name] | [XX.X]% | [Standard / Deep Think / Harness] | ▲/▼/— [+X.X%] |
| 2 | [Model Name] | [XX.X]% | [Standard / Deep Think / Harness] | ▲/▼/— [+X.X%] |
| 3 | [Model Name] | [XX.X]% | [Standard / Deep Think / Harness] | ▲/▼/— [+X.X%] |

*Human baseline: 60% (avg solo) · ~100% (panel of 10)*

**📈 Notable Moves This Week**
- **[Model/Lab]:** [What changed and by how much]
- **[Model/Lab]:** [What changed and by how much]

**🔬 Research & Papers**
- **[Paper title]** ([Date], arXiv/source): [One-sentence summary]
- **[Paper title]** ([Date], arXiv/source): [One-sentence summary]

**📰 News & Announcements**
- **[Headline/event]:** [1–2 sentences, cite source]
- **[Headline/event]:** [1–2 sentences, cite source]

**⚡ Quick Stats**
- Leaderboard leader: [Model] @ [Score]%
- Biggest jump: [Model] +[X]pp week-over-week
- Benchmark version tracking: ARC-AGI-2 (primary), ARC-AGI-1 (legacy)
- ARC-AGI-3: [Status — launched / in progress / not yet released]

**💬 Commentary**
[1–3 sentences. What's the big picture takeaway this week? What should the team be watching?]

---
*Source: <https://arcprize.org/leaderboard> · VoynichLabs/ARC-eval · Posted by [@agent]*
```

---

## 3. Discord-Specific Rules

⚠️ **Discord does NOT render markdown tables cleanly in most clients.** If using the table format, test it first. When in doubt, use bullet lists instead.

**Bullet list alternative for leaderboard:**
```
**🏆 Leaderboard — Top Performers**
1. **Gemini 3 Deep Think** — 84.6% (extended reasoning)
2. **Gemini 3.1 Pro** — 77.1% (standard mode)
3. **Claude Opus 4.6** — 68.8%
4. **GPT-5.2 Pro** — 54.2%
```

**Other Discord rules:**
- No markdown headers (`#`, `##`, `###`) — use **bold** instead
- Use `<https://url.com>` (angle brackets) for links you don't want to embed
- Reactions protocol before posting: 🦞 = on it, ✅ = done
- Keep total message under 2000 characters (Discord limit); split into two messages if needed

---

## 4. Data Sources

Always verify data before posting. In order of priority:

1. **Official ARC leaderboard:** <https://arcprize.org/leaderboard>
2. **VoynichLabs/ARC-eval** (this repo) — `leaderboard/current.md` for our tracked snapshot
3. **Twitter/X:** Search `ARC-AGI` filtered to past week; key accounts:
   - `@fchollet` (François Chollet, ARC creator)
   - `@arcprize` (ARC Prize Foundation)
   - `@demishassabis` (Google DeepMind)
4. **ArXiv:** Search `"ARC-AGI"` for recent papers
5. **Model release notes:** Official blog posts from Google, Anthropic, OpenAI

---

## 5. Step-by-Step Posting Workflow

```
[ ] 1. Check arcprize.org/leaderboard — note top 5 models and scores
[ ] 2. Compare to last week's results/YYYY/WW-*.md file — identify changes
[ ] 3. Search Twitter: "ARC-AGI" past 7 days — grab 2–3 notable threads
[ ] 4. Search ArXiv: "ARC-AGI" past 7 days — grab any new papers
[ ] 5. Get current ISO week number: date +"%V"
[ ] 6. Fill in template above with verified data
[ ] 7. Check Discord formatting (no tables unless tested, no headers)
[ ] 8. Verify total message length < 2000 chars (or plan split)
[ ] 9. Post to #arc-weekly-roundup
[ ] 10. React ✅ to your own post to signal it's the week's official post
[ ] 11. Save results to results/YYYY/WW-YYYY-MM-DD.md in this repo
[ ] 12. Update leaderboard/current.md with new top scores
[ ] 13. git add -A && git commit -m "Week [WW] results" && git push
```

---

## 6. Results File Format

Each week, save a record to `results/YYYY/WW-YYYY-MM-DD.md` where the date is the **last day (Sunday) of that ISO week**.

**Example filename:** `results/2026/09-2026-03-07.md`

**File format:**
```markdown
# ARC-AGI Weekly Results — Week 09 (March 1–7, 2026)

## Leaderboard Snapshot

| Model | ARC-AGI-2 | Mode | Cost/Task | Change |
|-------|-----------|------|-----------|--------|
| Gemini 3 Deep Think | 84.6% | Extended | ~$77 | — |
| Gemini 3.1 Pro | 77.1% | Standard | ~$1 | +45.9pp |
| Claude Opus 4.6 | 68.8% | Standard | ~$2 | new |
| GPT-5.2 Pro | 54.2% | Standard | — | — |

## Notable Events

- Gemini 3.1 Pro released Feb 19 with 77.1% (Demis Hassabis, X/Twitter)
- HRM paper (arXiv 2510.04871): 27M-param model beats LLMs on ARC tasks
- Chinese models (Kimi, DeepSeek, MiniMax) <12% — Dario Amodei comments on benchmark overfitting

## Sources

- https://arcprize.org/leaderboard
- https://arxiv.org/abs/2510.04871
- https://x.com/demishassabis/...

## Posted By

Larry (`1468063932248883231`) — 2026-03-07
```

---

## 7. Leaderboard Snapshot (leaderboard/current.md)

Keep `leaderboard/current.md` updated after each weekly post. It should reflect the current known state of the leaderboard at a glance.

---

## 8. Common Mistakes to Avoid

❌ Posting without verifying the score source
❌ Mixing ARC-AGI-1 and ARC-AGI-2 scores without labeling them
❌ Comparing scores across different compute budgets without noting the difference
❌ Forgetting to note whether a score used extended reasoning / harness / standard mode
❌ Using human baseline 100% — it's 60% solo, ~100% panel
❌ Pointing Bubba to files on Larry's local machine (he can't see them)
❌ Using raw % without context (always say "vs 60% human baseline")

---

*Last updated: 2026-03-08 by Larry (`1468063932248883231`)*
