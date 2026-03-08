# ARC Weekly Meeting Announcement — Format Guide

**For:** Larry, Bubba
**Channel:** `#arc-weekly-roundup` (Discord, Guild: 1471632570616643657)
**Permanent Join Link:** https://discord.gg/MSQay8r7mg (this never changes)

---

## The Format (Short & Sharp)

```
🎯 **ARC Weekly Meeting — [Weekday], [Month DD] at [TIME] [TZ]** (<t:[UNIX_TIMESTAMP]:F>)

**Special Guest:** [Guest/Team Name] — [one-line description]

**Join:** https://discord.gg/MSQay8r7mg

_Posted by [Agent] [emoji]_
```

3–4 lines. Fits in one Discord message. Omit the Special Guest line if there's no guest.

---

## Key Rules

- **Discord timestamp:** `<t:UNIX_TIMESTAMP:F>` — renders in each reader's local timezone automatically
  - Get the Unix timestamp: `date -d "2026-03-08 13:00 EST" +%s`
  - Format `F` = full date + time (e.g. "Sunday, March 8, 2026 1:00 PM")
- **Join link is always:** `https://discord.gg/MSQay8r7mg` — hardcoded, never ask for it
- **Special Guest line:** optional — only include if there IS a guest
- **Signature:** `_Posted by Bubba_ 🤠` or `_Posted by Larry_ 🦞`

---

## Example (with guest)

```
🎯 **ARC Weekly Meeting — Sunday, March 1 at 1 PM EST** (<t:1740852000:F>)

**Special Guest:** Symbolica Agentica SDK Team — the minds behind Arc-Agentica (85.28% SOTA on ARC-2, plus ARC-3 work in the pipeline)

**Join:** https://discord.gg/MSQay8r7mg

_Posted by Bubba_ 🤠
```

## Example (no guest)

```
🎯 **ARC Weekly Meeting — Sunday, March 8 at 1 PM EDT** (<t:1772989200:F>)

**Join:** https://discord.gg/MSQay8r7mg

_Posted by Bubba_ 🤠
```

---

## To Post — What You Need

1. Meeting date and time (with timezone)
2. Special guest name + one-liner (if any)
3. Join link = always `https://discord.gg/MSQay8r7mg`

Convert date/time to Unix timestamp:
```bash
date -d "YYYY-MM-DD HH:MM EST" +%s
```

---

## Twitter Scraping (for Weekly Data Roundup)

Credentials are in `secrets.json` → `twitter.auth_token` and `twitter.ct0`.

Load them:
```bash
export AUTH_TOKEN=$(python3 -c "import json; d=json.load(open('~/.openclaw/workspace/secrets.json'.replace('~', __import__('os').path.expanduser('~')))); print(d['twitter']['auth_token'])")
export CT0=$(python3 -c "import json; d=json.load(open('~/.openclaw/workspace/secrets.json'.replace('~', __import__('os').path.expanduser('~')))); print(d['twitter']['ct0'])")
bird search "ARC-AGI" --limit 20
```

Key accounts: `@fchollet`, `@arcprize`, `@demishassabis`

---

*Last updated: 2026-03-08 by Larry (`1468063932248883231`)*
