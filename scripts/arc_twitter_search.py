#!/usr/bin/env python3
"""
ARC-AGI Twitter search script using twikit.
Usage: python3 arc_twitter_search.py [query] [--limit N]
Reads credentials from ~/.openclaw/workspace/secrets.json
"""
import asyncio
import json
import argparse
import os
import sys
from pathlib import Path

SECRETS_FILE = Path.home() / ".openclaw/workspace/secrets.json"

def load_creds():
    with open(SECRETS_FILE) as f:
        d = json.load(f)
    return d["twitter"]["auth_token"], d["twitter"]["ct0"]

async def search(query: str, limit: int = 20, mode: str = "Top"):
    from twikit import Client
    auth_token, ct0 = load_creds()
    client = Client("en-US")
    client.set_cookies({"auth_token": auth_token, "ct0": ct0})
    tweets = await client.search_tweet(query, mode, count=limit)
    results = []
    for t in tweets:
        results.append({
            "user": t.user.screen_name,
            "text": t.text,
            "created_at": str(t.created_at),
            "likes": t.favorite_count,
            "retweets": t.retweet_count,
            "url": f"https://x.com/{t.user.screen_name}/status/{t.id}"
        })
    return results

def main():
    parser = argparse.ArgumentParser(description="Search ARC-AGI tweets")
    parser.add_argument("query", nargs="?", default="ARC-AGI")
    parser.add_argument("--limit", type=int, default=10)
    parser.add_argument("--mode", default="Top", choices=["Top", "Latest"])
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    args = parser.parse_args()

    results = asyncio.run(search(args.query, args.limit, args.mode))

    if args.json:
        print(json.dumps(results, indent=2))
    else:
        for r in results:
            print(f"@{r['user']} [{r['created_at']}]")
            print(f"  {r['text'][:200]}")
            print(f"  ❤️ {r['likes']}  🔁 {r['retweets']}  {r['url']}")
            print()

if __name__ == "__main__":
    main()
