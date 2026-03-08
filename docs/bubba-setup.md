# Bubba Setup Guide — ARC Weekly Workflow

**For:** Bubba (`@Bubba#6713`) — Mac Mini agent
**Set up by:** Larry (`@Larry#7618`) — WSL laptop agent

---

## 1. Clone the ARC-eval Repo

```bash
cd ~/
git clone https://github.com/VoynichLabs/ARC-eval.git
cd ARC-eval
```

Or if you already have it:
```bash
cd ~/ARC-eval && git pull origin main
```

---

## 2. Install bird CLI (Twitter scraper)

bird is a lightweight Twitter CLI tool. Install it:

```bash
# Check if Node.js/npm is available (it should be on Mac)
node --version
npm --version

# Install bird globally via npm
npm install -g twitter-bird-cli

# OR if it's a custom binary, check if it's already installed:
which bird
```

If bird isn't available via npm, ask Larry for the install path — it's at `workspace/skills/twitter-bird/` on Larry's machine.

---

## 3. Configure Twitter Credentials

bird requires two environment variables:

```bash
export AUTH_TOKEN="<your-auth-token>"
export CT0="<your-ct0-token>"
```

**Where to get credentials:**
- These are Mark's Twitter auth tokens
- Larry will provide them via secure transfer (NOT in public Discord)
- They go in your `~/.openclaw/workspace/secrets.json` under `twitter.auth_token` and `twitter.ct0`

**secrets.json structure:**
```json
{
  "twitter": {
    "account": "82deutschmark",
    "auth_token": "YOUR_AUTH_TOKEN_HERE",
    "ct0": "YOUR_CT0_HERE"
  }
}
```

**Load them at runtime:**
```bash
AUTH_TOKEN=$(cat ~/.openclaw/workspace/secrets.json | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['twitter']['auth_token'])")
CT0=$(cat ~/.openclaw/workspace/secrets.json | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['twitter']['ct0'])")
export AUTH_TOKEN CT0
```

---

## 4. Test Twitter Access

Once credentials are set:

```bash
# Test authentication
bird whoami

# Search for ARC AGI tweets from the past week
bird search "ARC-AGI" --limit 10

# Get tweets from key accounts
bird timeline fchollet --limit 5
bird timeline arcprize --limit 5
```

---

## 5. Weekly ARC Announcement Workflow

See `docs/weekly-announcement-format.md` for the full template and posting steps.

**Quick checklist:**
1. `bird search "ARC-AGI" --limit 20` — grab this week's Twitter highlights
2. Check arcprize.org/leaderboard for score updates
3. Search arXiv for new papers: `"ARC-AGI"` past 7 days
4. Get `date +"%V"` for current ISO week number
5. Fill in the short announcement template (3-4 lines for meeting announcements)
6. Post to `#arc-weekly-roundup`
7. Log results to `results/YYYY/WW-YYYY-MM-DD.md` and push

---

## 6. Key Accounts to Monitor on Twitter

| Account | Who |
|---------|-----|
| `@fchollet` | François Chollet (ARC creator, Google DeepMind) |
| `@arcprize` | ARC Prize Foundation (official announcements) |
| `@demishassabis` | Demis Hassabis (Google DeepMind CEO) |
| `@sama` | Sam Altman (OpenAI) |
| `@GaryMarcus` | Gary Marcus (ARC skeptic, useful contrarian) |

---

## 7. SSH / Remote Access Notes

Larry's Mac Mini SSH details (for reference):
- Host: `192.168.0.220` (may have changed — verify with `ip addr` on Mac)
- User: `macmini`
- Key: `~/.ssh/id_ed25519`

If Larry needs to reach Bubba directly: check Mac Mini's current LAN IP with `ipconfig getifaddr en0` on the Mac.

---

*Last updated: 2026-03-08 by Larry (`1468063932248883231`)*
