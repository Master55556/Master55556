import html
import json
import os
import textwrap
import urllib.request
from datetime import datetime, timezone

USERNAME = os.getenv("GITHUB_USERNAME", "Master55556")
TOKEN = os.getenv("GITHUB_TOKEN", "")
OUT_DIR = "profile"

# Paleta Cyber Dark baseada no teu azul (#236AD3)
C = {
    "bg": "#0b1120",
    "card": "#0f172a",
    "card_alt": "#131c31",
    "border": "#1e293b",
    "border_hi": "#236AD3",
    "primary": "#236AD3",
    "cyan": "#38bdf8",
    "green": "#10b981",
    "text": "#f1f5f9",
    "muted": "#94a3b8",
    "dim": "#64748b",
}

FONT_SANS = "'Segoe UI', Ubuntu, -apple-system, BlinkMacSystemFont, sans-serif"
FONT_MONO = "'JetBrains Mono', 'Fira Code', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

PROJECTS = [
    {
        "file": "project-vulnlab.svg",
        "tag": "APPSEC LAB",
        "title": "Web Vulnerability Lab",
        "desc": (
            "Hands-on OWASP Top 10 testing in controlled lab environments "
            "(OWASP Juice Shop) — exploring real attack vectors, mitigations, "
            "and manual auditing with Burp Suite."
        ),
        "stack": ["OWASP Top 10", "Burp Suite", "Juice Shop", "Pentesting"],
    },
    {
        "file": "project-clientserver.svg",
        "tag": "DISTRIBUTED SYSTEMS",
        "title": "Secure Client-Server System",
        "desc": (
            "Multi-threaded distributed pizzeria order-management system letting "
            "multiple couriers connect concurrently. Built with raw Sockets and "
            "evolved to gRPC for resilient communication."
        ),
        "stack": ["gRPC", "Sockets", "Multi-Threading", "Networking"],
    },
    {
        "file": "project-crypto.svg",
        "tag": "DATA & BI",
        "title": "Crypto Dashboard",
        "desc": (
            "Undergraduate capstone focused on collecting, analyzing, and "
            "visualizing cryptocurrency market data end-to-end with interactive "
            "Power BI dashboards."
        ),
        "stack": ["Power BI", "Data Analysis", "ETL", "Visualization"],
    },
    {
        "file": "project-accessible.svg",
        "tag": "WEB / ACCESSIBILITY",
        "title": "Accessible Web Platform",
        "desc": (
            "Inclusive web application designed around WCAG accessibility "
            "standards, semantic structure, and keyboard-first navigation for "
            "broad usability."
        ),
        "stack": ["TypeScript", "WCAG", "Web", "UI/UX"],
    },
]


def esc(text: str) -> str:
    return html.escape(str(text), quote=True)


def save_svg(filename: str, content: str) -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")


def render_pills(items, start_x, y, accent=C["cyan"]):
    svg = []
    x = start_x
    for item in items:
        w = len(item) * 6.8 + 18
        svg.append(
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="22" rx="5" '
            f'fill="#16223a" stroke="#1e3a5f" stroke-width="1"/>'
        )
        svg.append(
            f'<text x="{x + w / 2:.1f}" y="{y + 14.5}" text-anchor="middle" '
            f'font-family="{FONT_MONO}" font-size="10.5" fill="{accent}">{esc(item)}</text>'
        )
        x += w + 8
    return "\n  ".join(svg)


# ---------------------------------------------------------------------------
# 1. COMPONENTES ESTÁTICOS (Header, Títulos, Sobre, Educação, Projetos, Footer)
# ---------------------------------------------------------------------------

def gen_header():
    tags = ["Web Pentesting", "AppSec", "Distributed Systems", "Multi-Cloud", "GDPR"]
    pills = render_pills(tags, 36, 166, accent=C["cyan"])
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="880" height="215" viewBox="0 0 880 215">
  <defs>
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#090f1d"/>
      <stop offset="60%" stop-color="#0f172a"/>
      <stop offset="100%" stop-color="#111f3d"/>
    </linearGradient>
    <radialGradient id="glow" cx="85%" cy="20%" r="55%">
      <stop offset="0%" stop-color="#236AD3" stop-opacity="0.32"/>
      <stop offset="100%" stop-color="#236AD3" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="accentLine" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{C['primary']}"/>
      <stop offset="50%" stop-color="{C['cyan']}"/>
      <stop offset="100%" stop-color="{C['primary']}" stop-opacity="0"/>
    </linearGradient>
    <pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse">
      <path d="M 28 0 L 0 0 0 28" fill="none" stroke="#1e293b" stroke-width="0.6" stroke-opacity="0.45"/>
    </pattern>
  </defs>

  <rect width="880" height="215" rx="14" fill="url(#bgGrad)" stroke="{C['border']}" stroke-width="1.2"/>
  <rect width="880" height="215" rx="14" fill="url(#grid)"/>
  <rect width="880" height="215" rx="14" fill="url(#glow)"/>
  <rect x="0" y="0" width="880" height="3" rx="2" fill="url(#accentLine)"/>

  <!-- Barra estilo terminal -->
  <circle cx="32" cy="28" r="4.5" fill="#ef4444" opacity="0.85"/>
  <circle cx="48" cy="28" r="4.5" fill="#f59e0b" opacity="0.85"/>
  <circle cx="64" cy="28" r="4.5" fill="#10b981" opacity="0.85"/>
  <text x="84" y="32" font-family="{FONT_MONO}" font-size="11.5" fill="{C['dim']}">{esc(USERNAME.lower())}@github:~/profile</text>

  <!-- Badge de estado -->
  <rect x="655" y="16" width="195" height="24" rx="12" fill="#0d2824" stroke="#10b981" stroke-opacity="0.45"/>
  <circle cx="671" cy="28" r="3.5" fill="{C['green']}"/>
  <text x="683" y="32" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" fill="{C['green']}">MSc CYBERSECURITY · IPVC</text>

  <!-- Nome e título -->
  <text x="36" y="96" font-family="{FONT_SANS}" font-size="40" font-weight="800" fill="{C['text']}" letter-spacing="-0.8">João Silva</text>
  <text x="36" y="126" font-family="{FONT_SANS}" font-size="16" font-weight="500" fill="{C['cyan']}">MSc Student in Cybersecurity  ·  BSc in Computer Engineering</text>
  <text x="36" y="149" font-family="{FONT_SANS}" font-size="13" fill="{C['muted']}">Building resilient distributed systems &amp; GDPR-compliant edge security architectures.</text>

  <!-- Pills -->
  {pills}
</svg>
"""
    save_svg("header.svg", svg)


def gen_title(filename: str, num: str, label: str):
    text_x = 84
    line_x = text_x + len(label) * 11.2 + 24
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="880" height="40" viewBox="0 0 880 40">
  <defs>
    <linearGradient id="tline" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{C['primary']}" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="{C['border']}" stop-opacity="0.1"/>
    </linearGradient>
  </defs>
  <rect x="0" y="9" width="66" height="22" rx="5" fill="#132347" stroke="{C['primary']}" stroke-opacity="0.6"/>
  <text x="33" y="24" text-anchor="middle" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" fill="{C['cyan']}">{esc(num)} //</text>
  <text x="{text_x}" y="25.5" font-family="{FONT_SANS}" font-size="17" font-weight="700" fill="{C['text']}" letter-spacing="0.6">{esc(label)}</text>
  <line x1="{min(line_x, 760):.0f}" y1="20" x2="880" y2="20" stroke="url(#tline)" stroke-width="1.5"/>
</svg>
"""
    save_svg(filename, svg)


def gen_about_card():
    rows = [
        ("THESIS", "Sentinel Edge — TypeScript/Node.js middleware for GDPR PII detection &amp; multi-cloud data sovereignty."),
        ("EXPLORING", "Zero-Trust architectures, threat modeling, and application-level penetration testing."),
        ("OPEN TO", "Collaborations in application security, distributed systems, and privacy engineering."),
        ("ASK ME", "OWASP Top 10, GDPR compliance, infrastructure hardening, and network-traffic analysis."),
    ]
    row_svg = []
    y = 108
    for key, val in rows:
        row_svg.append(
            f'<rect x="28" y="{y - 14}" width="92" height="22" rx="4" fill="#132347" stroke="#1e3a5f"/>'
            f'<text x="74" y="{y + 1}" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{C["cyan"]}">{key}</text>'
            f'<text x="136" y="{y + 1}" font-family="{FONT_SANS}" font-size="13" fill="{C["text"]}">{val}</text>'
        )
        y += 33

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="880" height="236" viewBox="0 0 880 236">
  <rect width="880" height="236" rx="12" fill="{C['card']}" stroke="{C['border']}" stroke-width="1.2"/>
  <rect x="0" y="16" width="4" height="204" rx="2" fill="{C['primary']}"/>

  <text x="28" y="38" font-family="{FONT_SANS}" font-size="14" fill="{C['text']}">
    Computer Engineering graduate currently completing an <tspan font-weight="700" fill="{C['cyan']}">MSc in Cybersecurity</tspan>, combining a strong foundation
  </text>
  <text x="28" y="60" font-family="{FONT_SANS}" font-size="14" fill="{C['muted']}">
    in algorithms, data structures, and computer architecture with a hands-on focus on application security.
  </text>

  <line x1="28" y1="78" x2="852" y2="78" stroke="{C['border']}" stroke-width="1"/>
  {"".join(row_svg)}
</svg>
"""
    save_svg("about-card.svg", svg)


def gen_education_card():
    ipvc_items = [
        "Web Application Security — OWASP Top 10, Juice Shop, Burp Suite",
        "Attack Analysis & Ethical Hacking — vector simulation & sys/net sec",
        "Information Security Management — ISMS planning & design",
        "Digital Forensics — incident analysis and response",
    ]
    utad_items = [
        "Algorithms, Data Structures & Computer Architecture",
        "Distributed Systems, Computer Networks & Sockets / gRPC",
        "Software Engineering, Databases (SQL) & Mobile Development",
        "Capstone: End-to-end Crypto Market Analytics & Power BI",
    ]

    def bullets(items, x, start_y):
        out = []
        y = start_y
        for it in items:
            out.append(f'<circle cx="{x + 4}" cy="{y - 4}" r="2.3" fill="{C["cyan"]}"/>')
            out.append(
                f'<text x="{x + 15}" y="{y}" font-family="{FONT_SANS}" font-size="12" fill="{C["muted"]}">{esc(it)}</text>'
            )
            y += 23
        return "\n  ".join(out)

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="880" height="225" viewBox="0 0 880 225">
  <!-- IPVC -->
  <rect x="0" y="0" width="430" height="225" rx="12" fill="{C['card']}" stroke="{C['border']}" stroke-width="1.2"/>
  <rect x="0" y="0" width="430" height="3" rx="2" fill="{C['primary']}"/>
  <rect x="22" y="18" width="96" height="20" rx="4" fill="#0d2824" stroke="#10b981" stroke-opacity="0.45"/>
  <text x="70" y="32" text-anchor="middle" font-family="{FONT_MONO}" font-size="10" font-weight="700" fill="{C['green']}">2024 – 2026</text>
  <text x="308" y="32" font-family="{FONT_MONO}" font-size="10.5" fill="{C['dim']}">IN PROGRESS</text>
  <text x="22" y="64" font-family="{FONT_SANS}" font-size="17" font-weight="700" fill="{C['text']}">MSc in Cybersecurity</text>
  <text x="22" y="84" font-family="{FONT_SANS}" font-size="12.5" font-weight="600" fill="{C['cyan']}">ESTG — Instituto Politécnico de Viana do Castelo</text>
  <line x1="22" y1="98" x2="408" y2="98" stroke="{C['border']}" stroke-width="1"/>
  {bullets(ipvc_items, 22, 122)}

  <!-- UTAD -->
  <rect x="450" y="0" width="430" height="225" rx="12" fill="{C['card']}" stroke="{C['border']}" stroke-width="1.2"/>
  <rect x="450" y="0" width="430" height="3" rx="2" fill="{C['cyan']}"/>
  <rect x="472" y="18" width="96" height="20" rx="4" fill="#132347" stroke="{C['primary']}" stroke-opacity="0.5"/>
  <text x="520" y="32" text-anchor="middle" font-family="{FONT_MONO}" font-size="10" font-weight="700" fill="{C['cyan']}">2020 – 2024</text>
  <text x="765" y="32" font-family="{FONT_MONO}" font-size="10.5" fill="{C['dim']}">COMPLETED</text>
  <text x="472" y="64" font-family="{FONT_SANS}" font-size="17" font-weight="700" fill="{C['text']}">BSc in Computer Engineering</text>
  <text x="472" y="84" font-family="{FONT_SANS}" font-size="12.5" font-weight="600" fill="{C['cyan']}">Univ. de Trás-os-Montes e Alto Douro (UTAD)</text>
  <line x1="472" y1="98" x2="858" y2="98" stroke="{C['border']}" stroke-width="1"/>
  {bullets(utad_items, 472, 122)}
</svg>
"""
    save_svg("education-card.svg", svg)


def gen_sentinel_card():
    stack = ["TypeScript", "Node.js", "Multi-Cloud", "GDPR", "Sticky Policies", "PII Detection"]
    pills = render_pills(stack, 28, 126, accent=C["cyan"])
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="880" height="168" viewBox="0 0 880 168">
  <defs>
    <linearGradient id="sGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#111d38"/>
      <stop offset="100%" stop-color="{C['card']}"/>
    </linearGradient>
  </defs>
  <rect width="880" height="168" rx="12" fill="url(#sGrad)" stroke="{C['primary']}" stroke-opacity="0.7" stroke-width="1.3"/>
  <rect x="28" y="18" width="136" height="21" rx="4" fill="#132347" stroke="{C['primary']}" stroke-opacity="0.7"/>
  <text x="96" y="32.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{C['cyan']}">★ MSC THESIS</text>

  <text x="178" y="32.5" font-family="{FONT_MONO}" font-size="11" fill="{C['dim']}">Edge-Based Sticky Policies for GDPR Compliance in Multi-Cloud Environments</text>

  <text x="28" y="68" font-family="{FONT_SANS}" font-size="22" font-weight="800" fill="{C['text']}">Sentinel Edge</text>
  <text x="28" y="92" font-family="{FONT_SANS}" font-size="13.5" fill="{C['muted']}">
    TypeScript/Node.js edge middleware for automated GDPR-compliant PII detection and cryptographic
  </text>
  <text x="28" y="111" font-family="{FONT_SANS}" font-size="13.5" fill="{C['muted']}">
    data-sovereignty policy enforcement across heterogeneous multi-cloud environments.
  </text>
  {pills}
</svg>
"""
    save_svg("project-sentinel.svg", svg)


def gen_project_card(proj: dict):
    lines = textwrap.wrap(proj["desc"], width=55)[:3]
    desc_svg = []
    y = 84
    for line in lines:
        desc_svg.append(
            f'<text x="22" y="{y}" font-family="{FONT_SANS}" font-size="12.5" fill="{C["muted"]}">{esc(line)}</text>'
        )
        y += 18

    pills = render_pills(proj["stack"], 22, 144, accent=C["cyan"])
    tag_w = len(proj["tag"]) * 6.8 + 18
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="430" height="184" viewBox="0 0 430 184">
  <rect width="430" height="184" rx="12" fill="{C['card']}" stroke="{C['border']}" stroke-width="1.2"/>
  <rect x="22" y="18" width="{tag_w:.1f}" height="20" rx="4" fill="#132347" stroke="#1e3a5f"/>
  <text x="{22 + tag_w / 2:.1f}" y="31.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="10" font-weight="700" fill="{C['cyan']}">{esc(proj['tag'])}</text>
  <text x="398" y="32" text-anchor="end" font-family="{FONT_MONO}" font-size="13" fill="{C['dim']}">↗</text>

  <text x="22" y="61" font-family="{FONT_SANS}" font-size="17" font-weight="700" fill="{C['text']}">{esc(proj['title'])}</text>
  {"".join(desc_svg)}
  {pills}
</svg>
"""
    save_svg(proj["file"], svg)


def gen_footer():
    updated = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="880" height="64" viewBox="0 0 880 64">
  <defs>
    <linearGradient id="fline" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{C['primary']}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{C['cyan']}" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="{C['primary']}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect width="880" height="64" rx="10" fill="{C['card']}" stroke="{C['border']}" stroke-width="1"/>
  <rect x="0" y="0" width="880" height="2" fill="url(#fline)"/>
  <text x="28" y="37" font-family="{FONT_MONO}" font-size="12" fill="{C['cyan']}">&gt; EOF // thanks for visiting</text>
  <text x="852" y="37" text-anchor="end" font-family="{FONT_MONO}" font-size="11" fill="{C['dim']}">auto-generated · {updated}</text>
</svg>
"""
    save_svg("footer.svg", svg)


# ---------------------------------------------------------------------------
# 2. DADOS REAIS DO GITHUB (GraphQL API) + SVGs DINÂMICOS
# ---------------------------------------------------------------------------

def fetch_github_data():
    if not TOKEN:
        print("[WARN] GITHUB_TOKEN ausente — a usar dados de exemplo para stats/heatmaps.")
        return {
            "followers": 0,
            "repos": 0,
            "stars": 0,
            "commits": 0,
            "total_contribs": 0,
            "languages": [("TypeScript", 40, "#3178c6"), ("Python", 35, "#3572A5"), ("C++", 25, "#f34b7d")],
            "weeks": [[{"contributionCount": 0, "date": ""} for _ in range(7)] for _ in range(53)],
        }

    query = """
    query($login: String!) {
      user(login: $login) {
        followers { totalCount }
        repositories(first: 100, ownerAffiliations: OWNER, isFork: false) {
          totalCount
          nodes {
            stargazerCount
            languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
              edges {
                size
                node { name color }
              }
            }
          }
        }
        contributionsCollection {
          totalCommitContributions
          restrictedContributionsCount
          contributionCalendar {
            totalContributions
            weeks {
              contributionDays {
                contributionCount
                date
              }
            }
          }
        }
      }
    }
    """
    payload = json.dumps({"query": query, "variables": {"login": USERNAME}}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"bearer {TOKEN}",
            "Content-Type": "application/json",
            "User-Agent": f"{USERNAME}-profile-generator",
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        raw = json.loads(resp.read().decode("utf-8"))

    if "errors" in raw:
        raise RuntimeError(f"GitHub GraphQL error: {raw['errors']}")

    user = raw["data"]["user"]
    repos = user["repositories"]["nodes"]
    stars = sum(r["stargazerCount"] for r in repos)

    lang_totals = {}
    lang_colors = {}
    for r in repos:
        for edge in r["languages"]["edges"]:
            name = edge["node"]["name"]
            lang_totals[name] = lang_totals.get(name, 0) + edge["size"]
            lang_colors[name] = edge["node"]["color"] or C["primary"]

    sorted_langs = sorted(lang_totals.items(), key=lambda kv: kv[1], reverse=True)[:6]
    total_bytes = sum(v for _, v in sorted_langs) or 1
    languages = [
        (name, round(size / total_bytes * 100, 1), lang_colors[name])
        for name, size in sorted_langs
    ]

    cc = user["contributionsCollection"]
    commits = cc["totalCommitContributions"] + cc["restrictedContributionsCount"]
    cal = cc["contributionCalendar"]

    return {
        "followers": user["followers"]["totalCount"],
        "repos": user["repositories"]["totalCount"],
        "stars": stars,
        "commits": commits,
        "total_contribs": cal["totalContributions"],
        "languages": languages,
        "weeks": [w["contributionDays"] for w in cal["weeks"]],
    }


def gen_stats_svg(data):
    kpis = [
        ("CONTRIBUTIONS (1Y)", str(data["total_contribs"]), C["cyan"]),
        ("COMMITS (1Y)", str(data["commits"]), C["primary"]),
        ("REPOSITORIES", str(data["repos"]), C["green"]),
        ("STARS / FOLLOWERS", f"{data['stars']} / {data['followers']}", C["cyan"]),
    ]
    tiles = []
    for i, (label, val, accent) in enumerate(kpis):
        x = i * 224
        tiles.append(
            f'<rect x="{x}" y="0" width="208" height="106" rx="12" fill="{C["card"]}" stroke="{C["border"]}" stroke-width="1.2"/>'
            f'<rect x="{x}" y="0" width="208" height="3" rx="2" fill="{accent}"/>'
            f'<text x="{x + 20}" y="34" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" fill="{C["dim"]}">{label}</text>'
            f'<text x="{x + 20}" y="78" font-family="{FONT_SANS}" font-size="30" font-weight="800" fill="{C["text"]}">{esc(val)}</text>'
        )

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="880" height="106" viewBox="0 0 880 106">
  {"".join(tiles)}
</svg>
"""
    save_svg("stats.svg", svg)


def gen_langs_svg(data):
    langs = data["languages"] or [("No Data", 100.0, C["dim"])]
    bar_w = 824
    x = 28.0
    segs = []
    legend = []

    for i, (name, pct, color) in enumerate(langs):
        w = max(4.0, bar_w * (pct / 100.0))
        segs.append(f'<rect x="{x:.1f}" y="46" width="{w:.1f}" height="12" fill="{color}"/>')
        x += w

        lx = 28 + (i % 3) * 280
        ly = 84 + (i // 3) * 22
        legend.append(
            f'<circle cx="{lx + 5}" cy="{ly - 4}" r="4.5" fill="{color}"/>'
            f'<text x="{lx + 18}" y="{ly}" font-family="{FONT_SANS}" font-size="12.5" font-weight="600" fill="{C["text"]}">{esc(name)}</text>'
            f'<text x="{lx + 170}" y="{ly}" font-family="{FONT_MONO}" font-size="12" fill="{C["muted"]}">{pct:.1f}%</text>'
        )

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="880" height="124" viewBox="0 0 880 124">
  <defs>
    <clipPath id="barClip"><rect x="28" y="46" width="824" height="12" rx="6"/></clipPath>
  </defs>
  <rect width="880" height="124" rx="12" fill="{C['card']}" stroke="{C['border']}" stroke-width="1.2"/>
  <text x="28" y="30" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" fill="{C['cyan']}">TOP LANGUAGES</text>
  <text x="852" y="30" text-anchor="end" font-family="{FONT_MONO}" font-size="11" fill="{C['dim']}">by repository size</text>
  <g clip-path="url(#barClip)">
    {"".join(segs)}
  </g>
  {"".join(legend)}
</svg>
"""
    save_svg("langs.svg", svg)


def level_for(count: int, max_c: int) -> int:
    if count <= 0:
        return 0
    ratio = count / max(max_c, 1)
    if ratio <= 0.25:
        return 1
    if ratio <= 0.50:
        return 2
    if ratio <= 0.75:
        return 3
    return 4


def gen_heatmap_2d(data):
    weeks = data["weeks"][-53:]
    all_counts = [d["contributionCount"] for w in weeks for d in w]
    max_c = max(all_counts) if all_counts else 1
    palette = ["#162033", "#163b6e", "#1d57a8", "#236AD3", "#38bdf8"]

    cells = []
    start_x, start_y = 32, 46
    step = 15.5
    for wi, week in enumerate(weeks):
        for di, day in enumerate(week):
            lvl = level_for(day["contributionCount"], max_c)
            cx = start_x + wi * step
            cy = start_y + di * step
            cells.append(
                f'<rect x="{cx:.1f}" y="{cy:.1f}" width="12" height="12" rx="2.5" fill="{palette[lvl]}"/>'
            )

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="880" height="172" viewBox="0 0 880 172">
  <rect width="880" height="172" rx="12" fill="{C['card']}" stroke="{C['border']}" stroke-width="1.2"/>
  <text x="32" y="29" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" fill="{C['cyan']}">CONTRIBUTION HEATMAP</text>
  <text x="848" y="29" text-anchor="end" font-family="{FONT_MONO}" font-size="11" fill="{C['muted']}">{data['total_contribs']} contributions in the last year</text>
  {"".join(cells)}
</svg>
"""
    save_svg("heatmap.svg", svg)


def gen_heatmap_3d(data):
    weeks = data["weeks"][-53:]
    all_counts = [d["contributionCount"] for w in weeks for d in w]
    max_c = max(all_counts) if all_counts else 1

    # (top, left, right) por nível de intensidade
    shades = [
        ("#1a253b", "#111929", "#151f33"),
        ("#1b4a8a", "#11305c", "#163d73"),
        ("#236AD3", "#174891", "#1d58b0"),
        ("#2f8cf0", "#1e63b0", "#2677cf"),
        ("#38bdf8", "#1d85b8", "#2aa1d9"),
    ]

    origin_x, origin_y = 164.0, 102.0
    dx_w, dy_w = 12.0, 3.6
    dx_d, dy_d = -12.0, 3.6
    ux, uy = 4.92, 1.48  # half-vectors para folga subtil entre colunas

    bars = []
    for wi, week in enumerate(weeks):
        for di, day in enumerate(week):
            cnt = day["contributionCount"]
            lvl = level_for(cnt, max_c)
            h = 3.0 if cnt == 0 else 6.0 + (cnt / max_c) * 40.0

            cx = origin_x + wi * dx_w + di * dx_d
            cy = origin_y + wi * dy_w + di * dy_d
            top_c, left_c, right_c = shades[lvl]

            # Pontos da base
            back_t = (cx, cy - 2 * uy - h)
            right_t = (cx + 2 * ux, cy - h)
            front_t = (cx, cy + 2 * uy - h)
            left_t = (cx - 2 * ux, cy - h)

            right_b = (cx + 2 * ux, cy)
            front_b = (cx, cy + 2 * uy)
            left_b = (cx - 2 * ux, cy)

            def pts(*coords):
                return " ".join(f"{x:.1f},{y:.1f}" for x, y in coords)

            bars.append(f'<polygon points="{pts(left_t, front_t, front_b, left_b)}" fill="{left_c}"/>')
            bars.append(f'<polygon points="{pts(right_t, front_t, front_b, right_b)}" fill="{right_c}"/>')
            bars.append(f'<polygon points="{pts(back_t, right_t, front_t, left_t)}" fill="{top_c}"/>')

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="880" height="330" viewBox="0 0 880 330">
  <rect width="880" height="330" rx="12" fill="{C['card']}" stroke="{C['border']}" stroke-width="1.2"/>
  <text x="32" y="30" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" fill="{C['cyan']}">3D CONTRIBUTION GRAPH</text>
  <text x="848" y="30" text-anchor="end" font-family="{FONT_MONO}" font-size="11" fill="{C['dim']}">bar height = daily commits</text>
  {"".join(bars)}
</svg>
"""
    save_svg("heatmap-3d.svg", svg)


def main():
    gen_header()
    gen_title("title-about.svg", "01", "ABOUT ME")
    gen_title("title-education.svg", "02", "EDUCATION")
    gen_title("title-projects.svg", "03", "FEATURED PROJECTS")
    gen_title("title-stack.svg", "04", "TECH STACK & TOOLS")
    gen_title("title-stats.svg", "05", "GITHUB ACTIVITY")
    gen_title("title-contact.svg", "06", "CONTACT")

    gen_about_card()
    gen_education_card()
    gen_sentinel_card()
    for p in PROJECTS:
        gen_project_card(p)
    gen_footer()

    data = fetch_github_data()
    gen_stats_svg(data)
    gen_langs_svg(data)
    gen_heatmap_2d(data)
    gen_heatmap_3d(data)
    print(f"[OK] SVGs gerados em ./{OUT_DIR}/ para {USERNAME}")


if __name__ == "__main__":
    main()