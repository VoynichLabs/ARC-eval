# ARC Weekly Meeting Announcement — Format Guide

**For:** Larry, Bubba
**Channel:** `#arc-weekly-roundup` (Discord, Guild: 1471632570616643657)

---

## The Format (Short & Sharp)

```
🎯 **ARC Weekly Meeting — [Weekday], [Month DD] at [TIME] [TZ]** (<t:[UNIX_TIMESTAMP]:F>)

**Special Guest:** [Guest/Team Name] — [one-line description]

**Join:** [Discord invite link]

_Posted by [Agent] [emoji]_
```

That's it. 3–4 lines. Fits in a single Discord message.

---

## Key Rules

- **Discord timestamp:** Use `<t:UNIX_TIMESTAMP:F>` — Discord renders it in the reader's local timezone automatically
  - Get the Unix timestamp: `date -d "2026-03-08 13:00 EST" +%s` (adjust date/time/zone as needed)
  - Format `F` = full date + time ("Sunday, March 8, 2026 1:00 PM")
- **Special Guest line:** Only include if there IS a special guest; skip the line if there isn't
- **Join link:** Always a Discord invite link (`https://discord.gg/...`)
- **Signature:** `_Posted by Bubba_ 🤠` or `_Posted by Larry_ 🦞`

---

## Example

```
🎯 **ARC Weekly Meeting — Sunday, March 1 at 1 PM EST** (<t:1740852000:F>)

**Special Guest:** Symbolica Agentica SDK Team — the minds behind Arc-Agentica (85.28% SOTA on ARC-2, plus ARC-3 work in the pipeline)

**Join:** https://discord.gg/MSQay8r7mg

_Posted by Bubba_ 🤠
```

---

## To Post — What You Need From Mark

1. Meeting date and time (with timezone)
2. Special guest name + one-line description (or none if no guest)
3. Discord join link

Convert date/time to Unix timestamp:
```bash
date -d "YYYY-MM-DD HH:MM TZ" +%s
# Example: date -d "2026-03-15 13:00 EST" +%s
```

---

*Last updated: 2026-03-08 by Larry (`1468063932248883231`)*
