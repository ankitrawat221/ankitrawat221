#!/usr/bin/env python3
"""Generate assets/stats.svg from the live GitHub REST API (no third-party image services)."""
import json, os, sys, urllib.parse, urllib.request
from html import escape
from datetime import datetime, timezone

USER = os.environ.get("GH_USER", "ankitrawat221")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "stats.svg")
COLORS = {"JavaScript": "#F7DF1E", "C++": "#F34B7D", "HTML": "#E34F26", "CSS": "#7C3AED",
          "Python": "#3776AB", "TypeScript": "#3178C6", "Java": "#ED8B00", "C": "#9CA3AF",
          "Shell": "#89E051", "Jupyter Notebook": "#DA5B0B"}
FALLBACK = ["#00F2FE", "#7C3AED", "#22C55E", "#F59E0B", "#EC4899"]

def api(path):
    req = urllib.request.Request("https://api.github.com" + path,
                                 headers={"Accept": "application/vnd.github+json", "User-Agent": "profile-stats"})
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

def collect():
    user = api(f"/users/{USER}")
    repos = api(f"/users/{USER}/repos?per_page=100&type=owner")
    own = [r for r in repos if not r["fork"]]
    langs = {}
    for r in own[:40]:
        try:
            for k, v in api(f"/repos/{USER}/{urllib.parse.quote(r['name'])}/languages").items():
                langs[k] = langs.get(k, 0) + v
        except Exception:
            pass
    return {
        "repos": user["public_repos"], "followers": user["followers"],
        "stars": sum(r["stargazers_count"] for r in own), "forks": sum(r["forks_count"] for r in own),
        "since": user["created_at"][:4], "langs": sorted(langs.items(), key=lambda x: -x[1])[:5],
    }

def render(d):
    total = sum(v for _, v in d["langs"]) or 1
    kp = [("PUBLIC REPOS", d["repos"]), ("TOTAL STARS", d["stars"]), ("FORKS", d["forks"]), ("FOLLOWERS", d["followers"])]
    s = ['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="260" viewBox="0 0 1200 260" role="img" aria-label="GitHub statistics">',
         '<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#00F2FE"/><stop offset="1" stop-color="#7C3AED"/></linearGradient></defs>',
         '<rect width="1200" height="260" rx="18" fill="#0B0F19" stroke="#1F2937"/>',
         '<text x="36" y="44" fill="#00F2FE" font-family="Consolas,\'Courier New\',monospace" font-size="14" letter-spacing="3">// LIVE GITHUB TELEMETRY</text>',
         f'<text x="1164" y="44" text-anchor="end" fill="#6B7280" font-family="Consolas,\'Courier New\',monospace" font-size="12">@{USER} · since {d["since"]} · updated {datetime.now(timezone.utc):%Y-%m-%d}</text>']
    for i, (label, val) in enumerate(kp):
        x = 36 + i * 148
        s.append(f'<rect x="{x}" y="70" width="136" height="150" rx="12" fill="#111827" stroke="#1F2937"/>')
        s.append(f'<text x="{x+68}" y="140" text-anchor="middle" fill="url(#g)" font-family="Segoe UI,Roboto,Helvetica,Arial,sans-serif" font-size="44" font-weight="700">{val}</text>')
        s.append(f'<text x="{x+68}" y="172" text-anchor="middle" fill="#9CA3AF" font-family="Consolas,\'Courier New\',monospace" font-size="11" letter-spacing="1.5">{label}</text>')
    s.append('<text x="660" y="86" fill="#E5E7EB" font-family="Segoe UI,Roboto,Helvetica,Arial,sans-serif" font-size="14" font-weight="600">Top Languages</text>')
    if not d["langs"]:
        s.append('<text x="660" y="130" fill="#6B7280" font-family="Segoe UI,Roboto,Helvetica,Arial,sans-serif" font-size="13">Push more public repos to see language stats</text>')
    for i, (name, b) in enumerate(d["langs"]):
        y = 112 + i * 28
        pct = b / total * 100
        c = COLORS.get(name, FALLBACK[i % 5])
        s.append(f'<text x="660" y="{y+11}" fill="#D1D5DB" font-family="Consolas,\'Courier New\',monospace" font-size="12">{escape(name)}</text>')
        s.append(f'<rect x="790" y="{y}" width="300" height="12" rx="6" fill="#1F2937"/>')
        bw = f"{max(pct*3,6):.0f}"
        s.append(f'<rect x="790" y="{y}" width="{bw}" height="12" rx="6" fill="{c}"><animate attributeName="width" from="0" to="{bw}" dur="1.2s" begin="0s" fill="freeze"/></rect>')
        s.append(f'<text x="1164" y="{y+11}" text-anchor="end" fill="#9CA3AF" font-family="Consolas,\'Courier New\',monospace" font-size="12">{pct:.1f}%</text>')
    s.append('</svg>')
    return "\n".join(s)

if __name__ == "__main__":
    try:
        data = collect()
    except Exception as e:
        print("API error:", e, file=sys.stderr)
        if os.path.exists(OUT):
            print("Keeping the existing stats.svg (not overwritten).")
            sys.exit(0)
        data = {"repos": "—", "followers": "—", "stars": "—", "forks": "—", "since": "—", "langs": []}
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(render(data))
    print("wrote", OUT, data)
