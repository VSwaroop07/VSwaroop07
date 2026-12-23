#!/usr/bin/env python3
"""Infrastructure Pulse: render an SVG dashboard from public GitHub data.

Standard library only. Needs GITHUB_TOKEN and a username (--user or
GITHUB_REPOSITORY_OWNER). On any failure to read repositories the script exits
non-zero and leaves the previous SVG untouched.
"""
import argparse
import datetime as dt
import hashlib
import json
import os
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

API = "https://api.github.com/graphql"
DEFAULT_OUTPUT = Path(__file__).resolve().parent.parent / "assets" / "infrastructure-pulse.svg"
VERSION = "1"  # bump when the layout changes, to force a redraw

REPOS_QUERY = """
query($login:String!, $cursor:String) {
  user(login:$login) {
    repositories(first:100, after:$cursor, privacy:PUBLIC, ownerAffiliations:OWNER,
                 orderBy:{field:PUSHED_AT, direction:DESC}) {
      totalCount
      pageInfo { hasNextPage endCursor }
      nodes {
        name isPrivate isFork isArchived pushedAt stargazerCount
        languages(first:20, orderBy:{field:SIZE, direction:DESC}) {
          edges { size node { name } }
        }
      }
    }
  }
}"""

CALENDAR_QUERY = """
query($login:String!) {
  user(login:$login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}"""


class FetchError(RuntimeError):
    pass


def graphql(token, query, variables, attempts=3):
    body = json.dumps({"query": query, "variables": variables}).encode()
    headers = {"Authorization": f"Bearer {token}", "User-Agent": "infrastructure-pulse"}
    for attempt in range(1, attempts + 1):
        try:
            request = urllib.request.Request(API, data=body, headers=headers)
            with urllib.request.urlopen(request, timeout=30) as response:
                payload = json.load(response)
            if payload.get("errors"):
                raise FetchError("; ".join(e.get("message", "?") for e in payload["errors"]))
            return payload["data"]
        except urllib.error.HTTPError as err:
            wait = int(err.headers.get("Retry-After") or 5 * attempt)
            if err.code not in (403, 429, 500, 502, 503, 504) or wait > 60:
                raise FetchError(f"HTTP {err.code}") from err
            reason = f"HTTP {err.code}"
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as err:
            wait, reason = 5 * attempt, str(err)
        if attempt == attempts:
            raise FetchError(reason)
        print(f"retry {attempt}: {reason}", file=sys.stderr)
        time.sleep(wait)


def fetch_repos(token, login):
    repos, cursor = [], None
    while True:
        user = graphql(token, REPOS_QUERY, {"login": login, "cursor": cursor}).get("user")
        if not user:
            raise FetchError(f"user {login!r} not found (organisations are not supported)")
        page = user["repositories"]
        repos += [r for r in page["nodes"] if r and not r["isPrivate"]]
        if not page["pageInfo"]["hasNextPage"]:
            return repos
        cursor = page["pageInfo"]["endCursor"]


def fetch_calendar(token, login):
    """Return the contribution calendar, or None so the panel is omitted."""
    try:
        data = graphql(token, CALENDAR_QUERY, {"login": login})
        cal = data["user"]["contributionsCollection"]["contributionCalendar"]
        days = [(d["date"], d["contributionCount"]) for w in cal["weeks"] for d in w["contributionDays"]]
        return {"total": cal["totalContributions"], "days": days}
    except (FetchError, KeyError, TypeError) as err:
        print(f"contributions unavailable, omitting panel: {err}", file=sys.stderr)
        return None


def streaks(days):
    """(current, longest) within the calendar window. An empty today does not break a streak."""
    longest = run = 0
    for _, count in days:
        run = run + 1 if count else 0
        longest = max(longest, run)
    tail = days[:-1] if days and not days[-1][1] else days
    current = 0
    for _, count in reversed(tail):
        if not count:
            break
        current += 1
    return current, longest


def summarise(login, repos, calendar):
    # Forks and the profile repository itself would distort activity and languages.
    own = [r for r in repos if not r["isFork"] and r["name"].lower() != login.lower()]
    sizes = {}
    for repo in own:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            sizes[name] = sizes.get(name, 0) + edge["size"]
    total = sum(sizes.values())
    top = sorted(sizes.items(), key=lambda kv: (-kv[1], kv[0]))[:5]
    active = sorted((r for r in own if r["pushedAt"] and not r["isArchived"]),
                    key=lambda r: r["pushedAt"], reverse=True)[:4]
    return {
        "user": login,
        "repos": len(repos),
        "stars": sum(r["stargazerCount"] for r in own),
        "languages": [(n, round(100 * s / total, 1)) for n, s in top] if total else [],
        "recent": [(r["name"], r["pushedAt"][:10]) for r in active],
        "calendar": calendar,
    }


def fingerprint(data):
    raw = VERSION + json.dumps(data, sort_keys=True)
    return hashlib.sha256(raw.encode()).hexdigest()[:16]


def text(x, y, value, size=15, fill="#e6edf7", weight=400, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" '
            f'text-anchor="{anchor}">{escape(str(value))}</text>')


def rect(x, y, w, h, fill="#0d1526", stroke="#1f2d4a", rx=10):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}"/>'


def shell(height, body, mark, label):
    return ('<svg xmlns="http://www.w3.org/2000/svg" '
            f'viewBox="0 0 900 {height}" width="900" height="{height}" role="img" aria-label="{escape(label)}" '
            "font-family=\"ui-monospace,SFMono-Regular,Menlo,Consolas,monospace\">"
            f"<!-- data:{mark} -->{rect(.5, .5, 899, height - 1, '#070b14', rx=16)}{body}</svg>\n")


def render_pending():
    body = (text(32, 46, "Infrastructure Pulse", 20, weight=700)
            + text(32, 88, "status: awaiting first pipeline run", 16, "#fbbf24")
            + text(32, 118, "Run the 'Update Infrastructure Pulse' workflow to load public GitHub data.", 14, "#8b9bb8"))
    return shell(146, body, "pending", "Infrastructure Pulse, awaiting first run")


def render(data, stamp):
    muted, cyan, green, violet = "#8b9bb8", "#22d3ee", "#34d399", "#a78bfa"
    out = [text(32, 46, "Infrastructure Pulse", 20, weight=700),
           text(868, 46, f"last updated {stamp}", 13, green, anchor="end")]
    cal = data["calendar"]
    tiles = [("public repos", data["repos"]), ("stars earned", data["stars"])]
    if cal:
        current, longest = streaks(cal["days"])
        tiles += [("contributions · 1y", cal["total"]), ("current streak", f"{current}d"),
                  ("longest · 1y", f"{longest}d")]
    width = (836 - 12 * (len(tiles) - 1)) / len(tiles)
    for i, (label, value) in enumerate(tiles):
        x = round(32 + i * (width + 12), 1)
        out += [rect(x, 66, round(width, 1), 82), text(x + 14, 92, label, 12, muted),
                text(x + 14, 130, value, 28, cyan, 700)]

    out += [rect(32, 164, 412, 190), text(48, 192, "languages · public repos", 14, muted)]
    for i, (name, pct) in enumerate(data["languages"]):
        y = 220 + i * 29
        out += [text(48, y, name[:16], 14), rect(204, y - 10, 160, 8, "#16213a", "none", 4),
                rect(204, y - 10, max(3, round(1.6 * pct, 1)), 8, [cyan, violet, green, cyan, violet][i], "none", 4),
                text(428, y, f"{pct}%", 13, muted, anchor="end")]
    if not data["languages"]:
        out.append(text(48, 224, "no language data yet", 14, muted))

    out += [rect(456, 164, 412, 190), text(472, 192, "recent pushes", 14, muted)]
    for i, (name, day) in enumerate(data["recent"]):
        y = 222 + i * 34
        short = name if len(name) <= 28 else name[:27] + "…"
        out += [f'<circle cx="478" cy="{y - 5}" r="4" fill="{green if i == 0 else muted}"/>',
                text(492, y, short, 14, weight=700 if i == 0 else 400),
                text(852, y, day, 12, muted, anchor="end")]
    if not data["recent"]:
        out.append(text(472, 224, "no public activity yet", 14, muted))

    height = 376
    if cal and cal["days"]:
        out += [rect(32, 370, 836, 150), text(48, 396, "contribution activity · last 12 months", 14, muted)]
        peak = max(c for _, c in cal["days"]) or 1
        first = dt.date.fromisoformat(cal["days"][0][0])
        offset = (first.weekday() + 1) % 7  # Sunday = row 0
        shades = ["#16213a", "#0e4a5a", "#0e7490", "#06b6d4", "#67e8f9"]
        for i, (_, count) in enumerate(cal["days"]):
            week, row = divmod(i + offset, 7)
            level = 0 if not count else min(4, 1 + int(3.999 * count / peak))
            out.append(rect(round(52 + week * 15, 1), 410 + row * 14, 11, 11, shades[level], "none", 2))
        height = 540

    label = f"Infrastructure Pulse for {data['user']}: {data['repos']} public repositories, updated {stamp}"
    return shell(height, "".join(out), fingerprint(data), label)


def write_atomic(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False, encoding="utf-8") as tmp:
        tmp.write(content)
    os.chmod(tmp.name, 0o644)
    os.replace(tmp.name, path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--user", default=os.getenv("GITHUB_REPOSITORY_OWNER"))
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--placeholder", action="store_true", help="write the no-data panel")
    args = parser.parse_args()

    if args.placeholder:
        write_atomic(args.output, render_pending())
        return 0
    token = os.getenv("GITHUB_TOKEN")
    if not token or not args.user:
        print("error: set GITHUB_TOKEN and --user / GITHUB_REPOSITORY_OWNER", file=sys.stderr)
        return 2
    try:
        repos = fetch_repos(token, args.user)
    except (FetchError, KeyError, TypeError) as err:
        print(f"error: {err}; previous dashboard preserved", file=sys.stderr)
        return 1
    data = summarise(args.user, repos, fetch_calendar(token, args.user))
    if args.output.exists() and f"<!-- data:{fingerprint(data)} -->" in args.output.read_text(encoding="utf-8"):
        print("no data change; dashboard left as is")
        return 0
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    write_atomic(args.output, render(data, stamp))
    print(f"wrote {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
