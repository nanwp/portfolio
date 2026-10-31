#!/usr/bin/env python3
"""Build static/Nanda_Wijaya_Putra_CV.pdf from the same data the website renders.

    pip install reportlab      # once
    npm run cv                 # or: python3 scripts/cv/build_cv.py

Profile facts and every experience bullet come from src/lib/data/{profile,experiences}.json, so a fix
there lands on the site and in the CV together. Sections that only exist in the CV live below.
The build fails if the CV no longer fits on one A4 page.
"""

import json
import re
import sys
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    HRFlowable,
    KeepTogether,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "src" / "lib" / "data"
OUT = ROOT / "static" / "Nanda_Wijaya_Putra_CV.pdf"

PHONE = "+62 821-1441-0192"  # CV only, so it stays out of the site's JS bundle

# Facts below come from src/lib/data/caseStudies.ts; keep them in step with it.
PROJECTS = [
    {
        "name": "Employee Loan Platform (Koperasi SaaS)",
        "meta": "Independent build · Go, PostgreSQL RLS, Vue 3",
        "date": "2026",
        "text": "Multi-tenant lending SaaS with two-tier approval and payroll-deduction billing; PostgreSQL row-level "
        "security isolates tenants across 14 tables, and 534 Go tests (incl. an RLS suite) run against a real Postgres.",
    },
    {
        "name": "Majelis Maqbul Qur'ani: App & CMS",
        "meta": "Go, Flutter, Vue 3",
        "date": "2026",
        "text": "Go API (83 endpoints), Vue 3 admin CMS and Flutter member app, live on the web and Google Play (v1.3); "
        "direct-to-S3 presigned uploads served via CloudFront, FCM push with deep links, OpenTelemetry metrics.",
        "link": ("majelismaqbulqurani.org", "https://majelismaqbulqurani.org/"),
    },
    {
        "name": "nansql",
        "meta": "Open-source Go library: an ergonomic wrapper around sqlx",
        "date": "",
        "link": ("github.com/nanwp/nansql", "https://github.com/nanwp/nansql"),
    },
]

EDUCATION = {
    "school": "Institut Pertanian Bogor (IPB University)",
    "degree": "B.A.Sc. Software Engineering Technology",
    "date": "Aug 2021 – Jul 2025",
    "bullets": [
        "Thesis: <i>Comprehensive Observability Integration Using Logs, Metrics, and Tracing to Enhance "
        "Reliability and Scalability of Backend Systems</i>",
        "Top 10 Finalist, Hackfest by Google Developer Student Indonesia — of 700+ teams",
    ],
}

SKILLS = [
    ("Languages", "Go, SQL, TypeScript, JavaScript, Python"),
    ("Backend & Messaging", "gRPC, Protobuf, REST, Echo, Gin, NATS, Apache Kafka, Google Pub/Sub, idempotent consumers"),
    ("Data Stores", "PostgreSQL (incl. row-level security), MySQL, MongoDB, Redis, Elasticsearch"),
    ("Observability", "OpenTelemetry, Prometheus, Grafana, Loki (LogQL), distributed tracing, alerting"),
    ("Cloud & DevOps", "AWS (ECS, EC2, RDS, ALB, S3, CloudFront), Kubernetes, Helm, Docker, GitLab CI, Nginx"),
    ("Practices", "Unit & regression testing, code review, microservices, on-call incident response"),
]

# ── Typography ──────────────────────────────────────────────────────────────
INK, MUTED, RULE, LINK = HexColor("#111111"), HexColor("#4a4a4a"), HexColor("#9a9a9a"), HexColor("#1a4f8a")
BODY = 8.6


def style(name, size=BODY, font="Helvetica", color=INK, leading=None, **kw):
    return ParagraphStyle(name, fontName=font, fontSize=size, leading=leading or size * 1.2, textColor=color, **kw)


S = {
    "name": style("name", 19, "Helvetica-Bold", leading=21),
    "title": style("title", 10.2, color=MUTED, leading=12.4),
    "contact": style("contact", 8.5, color=MUTED, leading=10.5),
    "avail": style("avail", 8.3, "Helvetica-Oblique", MUTED, 10),
    "section": style("section", 9.8, "Helvetica-Bold", leading=11, spaceBefore=6),
    "body": style("body", leading=10.3),
    "head": style("head", 9.4, leading=11.2),
    "role": style("role", 8.9, leading=10.8),
    "date": style("date", 8.3, color=MUTED, leading=11, alignment=TA_RIGHT),
    "context": style("context", 8.3, "Helvetica-Oblique", MUTED, 10),
    "bullet": style("bullet", leading=10.3, leftIndent=9.5, bulletIndent=1.5, spaceAfter=1.1),
    "skill": style("skill", leading=10.6),
}

# The standard PDF fonts only cover Windows-1252, so anything else would render as a blank box.
SUBSTITUTE = {"−": "-", "→": "->", "↔": "<->", " ": " "}


def t(text):
    """Escape plain data for a Paragraph and make sure every glyph exists in the font."""
    for bad, good in SUBSTITUTE.items():
        text = text.replace(bad, good)
    text.encode("cp1252")  # raises on a character the PDF cannot show
    return escape(text)


def link(label, href):
    return f'<a href="{href}" color="{LINK.hexval().replace("0x", "#")}">{t(label)}</a>'


def muted(text):
    return f'<font color="{MUTED.hexval().replace("0x", "#")}">{text}</font>'


def row(left, right, left_style, date_w=96):
    """One line with text on the left and a date flush right."""
    table = Table(
        [[Paragraph(left, left_style), Paragraph(t(right), S["date"])]],
        colWidths=[WIDTH - date_w, date_w],
    )
    table.setStyle(
        TableStyle(
            [
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                ("TOPPADDING", (0, 0), (-1, -1), 0),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
                ("VALIGN", (0, 0), (-1, -1), "BOTTOM"),
            ]
        )
    )
    return table


LABEL = re.compile(r"^([A-Z][A-Za-z\- ]{2,40}):\s")


def bullet(text, raw=False):
    body = text if raw else t(text)
    if not raw:
        body = LABEL.sub(lambda m: f"<b>{m.group(1)}:</b> ", body, count=1)
    return Paragraph(body, S["bullet"], bulletText="•")


def section(title):
    return [
        Paragraph(title.upper(), S["section"]),
        HRFlowable(width="100%", thickness=0.6, color=RULE, spaceBefore=1.5, spaceAfter=3),
    ]


# ── Content ─────────────────────────────────────────────────────────────────
MARGIN_X, MARGIN_TOP, MARGIN_BOTTOM = 36, 28, 24
WIDTH = A4[0] - 2 * MARGIN_X


def header(profile):
    host = lambda url: re.sub(r"^https?://(www\.)?", "", url).rstrip("/")
    sep = muted("  |  ")
    contact = sep.join(
        [
            t(profile["location"]),
            t(PHONE),
            link(profile["email"], f"mailto:{profile['email']}"),
            link(host(profile["website"]), profile["website"]),
            link(host(profile["links"]["github"]), profile["links"]["github"]),
            link(host(profile["links"]["linkedin"]), profile["links"]["linkedin"]),
        ]
    )
    return [
        Paragraph(t(profile["name"]), S["name"]),
        Paragraph(t(profile["title"]), S["title"]),
        Spacer(0, 1.5),
        Paragraph(contact, S["contact"]),
        Paragraph(t(f"{profile['availability']} — {' / '.join(profile['relocation'])}"), S["avail"]),
        *section("Summary"),
        Paragraph(t(profile["summary"]), S["body"]),
    ]


def experience(companies):
    out = section("Professional Experience")
    for c, company in enumerate(companies):
        roles = company["roles"]
        block = []
        if len(roles) == 1:
            r = roles[0]
            left = f"<b>{t(company['company'])}</b>  —  {t(r['title'])}{muted(t(' · ' + r['type']))}"
            block += [row(left, r["date"], S["head"]), Paragraph(t(company["context"]), S["context"])]
            block += [bullet(d) for d in r["description"]]
            out.append(KeepTogether(block))
        else:
            # Same employer, several roles: one company header, roles stacked newest first.
            span = f"{roles[-1]['date'].split('–')[0].strip()} – {roles[0]['date'].split('–')[-1].strip()}"
            out.append(row(f"<b>{t(company['company'])}</b>", span, S["head"]))
            out.append(Paragraph(t(company["context"]), S["context"]))
            for i, r in enumerate(roles):
                role_block = [Spacer(0, 2.2 if i == 0 else 3)]
                role_block.append(row(f"<b>{t(r['title'])}</b>{muted(t(' · ' + r['type']))}", r["date"], S["role"]))
                role_block += [bullet(d) for d in r["description"]]
                out.append(KeepTogether(role_block))
        if c < len(companies) - 1:
            out.append(Spacer(0, 4.5))
    return out


def projects():
    out = section("Selected Projects")
    for p in PROJECTS:
        left = f"<b>{t(p['name'])}</b>  —  {muted(t(p['meta']))}"
        if p.get("link"):
            left += muted("  ·  ") + link(*p["link"])
        out.append(row(left, p["date"], S["role"], date_w=30))
        if p.get("text"):
            out.append(bullet(p["text"]))
        out.append(Spacer(0, 1.8))
    return out


def education():
    e = EDUCATION
    return [
        *section("Education"),
        row(f"<b>{t(e['school'])}</b>  —  {t(e['degree'])}", e["date"], S["head"]),
        *[bullet(b, raw=True) for b in e["bullets"]],
    ]


def skills():
    return [*section("Skills"), *[Paragraph(f"<b>{t(k)}:</b> {t(v)}", S["skill"]) for k, v in SKILLS]]


def main():
    profile = json.loads((DATA / "profile.json").read_text())
    companies = json.loads((DATA / "experiences.json").read_text())

    # SimpleDocTemplate's frame pads 6pt on every side, which would push paragraphs right of the
    # full-width date rows; a zero-padding frame keeps one left edge.
    frame = Frame(MARGIN_X, MARGIN_BOTTOM, WIDTH, A4[1] - MARGIN_TOP - MARGIN_BOTTOM, 0, 0, 0, 0)
    doc = BaseDocTemplate(
        str(OUT),
        pageTemplates=[PageTemplate("cv", [frame])],
        pagesize=A4,
        leftMargin=MARGIN_X,
        rightMargin=MARGIN_X,
        topMargin=MARGIN_TOP,
        bottomMargin=MARGIN_BOTTOM,
        title=f"{profile['name']} — Resume",
        author=profile["name"],
        subject=profile["title"],
        creator="scripts/cv/build_cv.py",
        keywords=[
            "Go", "Golang", "backend engineer", "microservices", "distributed systems", "payments", "gRPC",
            "NATS", "Kafka", "Kubernetes", "AWS", "observability", "OpenTelemetry", "Prometheus", "Grafana",
            "PostgreSQL",
        ],
    )
    story = [*header(profile), *experience(companies), *projects(), *education(), *skills()]
    doc.build(story)

    print(f"wrote {OUT.relative_to(ROOT)} ({doc.page} page{'s' if doc.page > 1 else ''})")
    if doc.page > 1:
        sys.exit("CV no longer fits on one A4 page: trim a bullet or tighten spacing.")


if __name__ == "__main__":
    main()
