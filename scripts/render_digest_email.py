#!/usr/bin/env python3
"""
Compact 760px Executive HTML Email Renderer for darkweb-x-threat-digest.

Visually & structurally aligned with the web dashboard (https://cyberdigestdaily.com/):
  - Matching header banner (#0f243e navy + 4px #c8102e crimson border + INFOCON pill)
  - Matching 5 KPI cards (#60a5fa, #ef4444, #3b82f6, #f59e0b, #a855f7) with 1-to-1 derived counts
  - Matching rounded status pills (CONFIRMED/KEV/ZERO-DAY/Blocked=#b91c1c, UNVERIFIED=#475569,
    ADVISORY/RESEARCH=#1d4ed8, REPORTED/Partial=#b45309, OK/GREEN=#15803d)
  - Enrichment & Coverage strip + 3-bullet Executive Takeaways & Priority Actions callout
  - 6-column CVE/EPSS/KEV/CNVD table matching App.jsx Tab 2 + Active Zero-Days callout
  - 6-column Source Statistics table matching App.jsx Tab 3 (with Status pill column)
  - Compact HTML/CSS staying well under Gmail's 102 KB clipping limit (--strict-size)

Usage:
  python3 scripts/render_digest_email.py --input digest.json --out digest_email.html --strict-size
"""

import argparse
import json
import sys
from html import escape

DASHBOARD_URL = "https://cyberdigestdaily.com/"
GMAIL_WARN_BYTES = 95 * 1024
GMAIL_CLIP_BYTES = 100 * 1024

# Exact pill palette from web/src/App.jsx & web/src/styles.css
PILL_STYLES = {
    "CONFIRMED": "background:#b91c1c;color:#ffffff;",
    "IN KEV": "background:#b91c1c;color:#ffffff;",
    "KEV": "background:#b91c1c;color:#ffffff;",
    "ZERO-DAY": "background:#b91c1c;color:#ffffff;",
    "BLOCKED": "background:#b91c1c;color:#ffffff;",
    "UNVERIFIED": "background:#475569;color:#ffffff;",
    "PRECAUTIONARY": "background:#1d4ed8;color:#ffffff;",
    "ADVISORY": "background:#1d4ed8;color:#ffffff;",
    "RESEARCH": "background:#1d4ed8;color:#ffffff;",
    "REPORTED": "background:#b45309;color:#ffffff;",
    "PARTIAL": "background:#b45309;color:#ffffff;",
    "OK": "background:#15803d;color:#ffffff;",
    "GREEN": "background:#15803d;color:#ffffff;",
    "YELLOW": "background:#b45309;color:#ffffff;",
    "ORANGE": "background:#c2410c;color:#ffffff;",
    "RED": "background:#b91c1c;color:#ffffff;",
}


def render_pill(label: str, text_override: str = "") -> str:
    key = label.upper()
    style = PILL_STYLES.get(key, "background:#b45309;color:#ffffff;")
    if text_override:
        text = text_override
    elif key == "UNVERIFIED":
        text = "UNVERIFIED"
    elif key == "KEV":
        text = "IN KEV"
    else:
        text = key
    return f'<span class="pill" style="{style}">{escape(text)}</span>'


def source_status_pill(access_status: str, note: str = "") -> str:
    acc = str(access_status or "ok").lower()
    if acc in ("blocked", "error"):
        label = f"Blocked ({note})" if note else "Blocked"
        return render_pill("BLOCKED", label)
    if acc == "partial":
        label = f"Partial ({note})" if note else "Partial"
        return render_pill("PARTIAL", label)
    label = f"OK ({note})" if note else "OK"
    return render_pill("OK", label)


def render_links(sources: list[dict]) -> str:
    return " · ".join(
        f'<a href="{escape(s["url"])}" class="lnk">{escape(s.get("label") or s.get("name", "Source"))}</a>'
        for s in sources
    )


def render_focus_card(item: dict, border_color: str, bg_color: str) -> str:
    pill = render_pill(item.get("status", "CONFIRMED"))
    return (
        f'<div class="fc" style="border-left:4px solid {border_color};background:{bg_color};">'
        f'<div class="ft">{pill}{escape(item["title"])}</div>'
        f'<div class="ts">{escape(item["timestamp"])}</div>'
        f'<div class="sm">{escape(item["summary"])}</div>'
        f'<div class="sr"><b>Sources:</b> {render_links(item.get("sources", []))}</div>'
        f"</div>"
    )


def render_digest_row(num: int, item: dict) -> str:
    pill = render_pill(item.get("status", "CONFIRMED"))
    return (
        f'<div class="di">'
        f'<div class="dt"><span class="dn">#{num}</span>{pill}{escape(item["title"])}'
        f' <span class="ts">({escape(item["timestamp"])})</span></div>'
        f'<div class="sm">{escape(item["summary"])} '
        f'<span class="sr">[{render_links(item.get("sources", []))}]</span></div>'
        f"</div>"
    )


def render_html(data: dict) -> str:
    meta = data["meta"]
    takeaways = data.get("executive_takeaways", [])
    hk_items = data.get("hong_kong", [])
    au_items = data.get("australia", [])
    trans_direct = data.get("transportation_direct", [])
    trans_adjacent = data.get("transportation_adjacent", [])
    vulns = data.get("vulnerabilities", [])
    zerodays = data.get("unassigned_zerodays", [])
    cat_a = data.get("cat_confirmed", [])
    cat_b = data.get("cat_malware_vulns", [])
    cat_c = data.get("cat_unverified", [])
    cat_d = data.get("cat_research_advisories", [])
    source_groups = data.get("source_groups", [])

    # Ransomware section: use explicit data["ransomware"] array if provided, otherwise auto-filter
    if "ransomware" in data:
        ransomware_items = data.get("ransomware", [])
    else:
        import re as _re
        _rw_re = _re.compile(r"\bransomware\b|\bransomlook\b|ransomware\.live|\bransom-db\b|\bextortion\b|\blockbit\b|\bqilin\b|\bakira\b|\bclop\b|\bblackcat\b|\balphv\b|\brhysida\b|\binc\s+ransom\b|\bdragonforce\b|\bsafepay\b|\bsinobi\b|\b(?:play|fog|wasp|n0n|medusa|lynx|emperador|mimori|syntax)\s+(?:ransomware|gang|group|leak|published|claimed|extortion)\b|\(group:\s*[^)]+\)|\bby\s+(?:n0n|wasp|emperador|mimori|play|fog)\b", _re.I)
        ransomware_items = [
            it for it in (cat_a + cat_b + cat_c + cat_d)
            if _rw_re.search(
                f"{it.get('title','')} {it.get('summary','')} "
                + " ".join(s.get("name", "") for s in it.get("sources", []))
            )
        ]

    # Strict 1-to-1 derived counts
    unique_total = len(cat_a) + len(cat_b) + len(cat_c) + len(cat_d)
    hk_count = len(hk_items)
    au_count = len(au_items)
    td_count = len(trans_direct)
    ta_count = len(trans_adjacent)
    rw_count = len(ransomware_items)
    cve_count = len(vulns)
    kev_count = sum(1 for v in vulns if v.get("in_kev"))

    total_sources = sum(len(g["rows"]) for g in source_groups)
    total_raw = sum(r.get("raw", 0) for g in source_groups for r in g["rows"])
    total_excl = sum(r.get("excl", 0) for g in source_groups for r in g["rows"])
    total_merged = max(0, total_raw - total_excl - unique_total)
    blocked_count = sum(
        1 for g in source_groups for r in g["rows"]
        if str(r.get("access_status", "ok")).lower() in ("blocked", "error")
    )

    infocon = str(meta.get("infocon", "GREEN")).upper()
    infocon_pill = render_pill(infocon, infocon)

    # Executive Takeaways Box (matches .takeaways-box in web/src/styles.css)
    takeaways_html = ""
    if takeaways:
        bullets = "".join(
            f'<li style="margin:3px 0;"><b>{escape(t["label"])}:</b> {escape(t["text"])}</li>'
            for t in takeaways
        )
        takeaways_html = (
            '<tr><td style="padding:8px 24px 4px 24px;">'
            '<div style="background:#ffffff;border:1px solid #d5dde8;border-left:4px solid #c8102e;border-radius:6px;padding:10px 14px;">'
            '<div style="font-size:11.5px;font-weight:800;color:#0f172a;text-transform:uppercase;letter-spacing:0.5px;margin-bottom:5px;">Executive Takeaways &amp; Priority Actions</div>'
            f'<ul style="margin:0;padding-left:18px;font-size:12.5px;color:#334155;line-height:1.45;">{bullets}</ul>'
            "</div></td></tr>"
        )

    # Filtered Focus Sections (matching web accent colors: HK=#ef4444, AU=#3b82f6, TR=#f59e0b)
    hk_html = (
        "".join(render_focus_card(i, "#ef4444", "#fef2f2") for i in hk_items)
        if hk_items else '<p class="empty">0 direct Hong Kong matches in this window.</p>'
    )
    au_html = (
        "".join(render_focus_card(i, "#3b82f6", "#eff6ff") for i in au_items)
        if au_items else '<p class="empty">0 direct Australia matches in this window.</p>'
    )
    td_html = (
        "".join(render_focus_card(i, "#f59e0b", "#fffbeb") for i in trans_direct)
        if trans_direct else '<p class="empty">0 direct Transportation matches in this window.</p>'
    )
    ta_html = ""
    if trans_adjacent:
        ta_cards = "".join(render_focus_card(i, "#f59e0b", "#fffdf5") for i in trans_adjacent)
        ta_html = (
            '<div style="border-top:2px dashed #f59e0b;margin:10px 0 8px 0;"></div>'
            f'<div class="sublbl" style="color:#b45309;">Adjacent / Travel &amp; Logistics ({ta_count})</div>'
            f"{ta_cards}"
        )

    # Section 4: 6-column CVE table matching App.jsx Tab 2
    vuln_rows = ""
    for idx, v in enumerate(vulns):
        is_kev = bool(v.get("in_kev"))
        bg = "#fef2f2" if is_kev else ("#ffffff" if idx % 2 == 0 else "#f8fafc")
        cnvd = v.get("cnvd", "")
        cnvd_html = (
            f'<div style="font-size:10.5px;color:#475569;margin-top:2px;">{escape(cnvd)}</div>'
            if cnvd and cnvd.lower() != "not mapped" else ""
        )
        zd_html = (
            f'<div style="margin-top:3px;">{render_pill("ZERO-DAY")}</div>'
            if v.get("is_zero_day") else ""
        )
        kev_cell = (
            f'{render_pill("IN KEV")}<div style="font-size:10.5px;color:#334155;margin-top:3px;">{escape(v.get("kev_detail", ""))}</div>'
            if is_kev else render_pill("REPORTED", v.get("kev_detail", "Not in KEV"))
        )
        vuln_rows += (
            f'<tr style="background:{bg};">'
            f'<td class="vc" style="white-space:nowrap;"><a href="{escape(v["url"])}" style="color:#1d4ed8;font-weight:700;text-decoration:none;">{escape(v["cve"])}</a>{zd_html}{cnvd_html}</td>'
            f'<td class="vc">{escape(v["product"])}</td>'
            f'<td class="vc">{escape(v["cvss_cwe"])}</td>'
            f'<td class="vc">{escape(v["epss"])}</td>'
            f'<td class="vc">{kev_cell}</td>'
            f'<td class="vc">{escape(v["action"])}</td>'
            f"</tr>"
        )

    zeroday_html = ""
    if zerodays:
        zd_items = "".join(
            f'<li style="margin:3px 0;">{render_pill("ZERO-DAY")}<b>{escape(z["name"])}</b> — '
            f'{escape(z["summary"])} [{render_links(z.get("sources", []))}]</li>'
            for z in zerodays
        )
        zeroday_html = (
            '<div style="margin-top:10px;background:#fef2f2;border:1px solid #fecaca;border-left:4px solid #ef4444;border-radius:6px;padding:8px 12px;">'
            f'<div style="font-size:11.5px;font-weight:800;color:#b91c1c;text-transform:uppercase;margin-bottom:4px;">Active Zero-Days / Unassigned CVEs ({len(zerodays)})</div>'
            f'<ul style="margin:0;padding-left:18px;font-size:12px;color:#334155;line-height:1.45;">{zd_items}</ul>'
            "</div>"
        )

    # Section 5: Ransomware Victims & Leak-Site Activity
    rw_html = (
        "".join(render_focus_card(i, "#991b1b", "#fef2f2") for i in ransomware_items)
        if ransomware_items else '<p class="empty">0 ransomware incidents or leak-site claims in this window.</p>'
    )

    # Section 6: Global Consolidated Digest
    num = 1
    cat_a_html = ""
    for item in cat_a:
        cat_a_html += render_digest_row(num, item)
        num += 1
    cat_b_html = ""
    for item in cat_b:
        cat_b_html += render_digest_row(num, item)
        num += 1
    cat_c_html = ""
    for item in cat_c:
        cat_c_html += render_digest_row(num, item)
        num += 1
    cat_d_html = ""
    for item in cat_d:
        cat_d_html += render_digest_row(num, item)
        num += 1

    # Section 6: 6-column Source Statistics Table matching App.jsx Tab 3
    stats_rows = ""
    for grp in source_groups:
        stats_rows += (
            f'<tr style="background:#e2e8f0;"><td colspan="6" class="sg">{escape(grp["title"])}</td></tr>'
        )
        for idx, r in enumerate(grp["rows"]):
            bg = "#ffffff" if idx % 2 == 0 else "#f8fafc"
            pill = source_status_pill(r.get("access_status", "ok"), r.get("note", ""))
            stats_rows += (
                f'<tr style="background:{bg};">'
                f'<td class="sc">{escape(r["source"])}</td>'
                f'<td class="sc tc">{r.get("raw", 0)}</td>'
                f'<td class="sc tc">{r.get("excl", 0)}</td>'
                f'<td class="sc tc">{r.get("merged", 0)}</td>'
                f'<td class="sc tc"><b>{escape(str(r.get("unique", "0 (0)")))}</b></td>'
                f'<td class="sc">{pill}</td>'
                f"</tr>"
            )

    stats_rows += (
        f'<tr style="background:#0f243e;color:#ffffff;font-weight:700;">'
        f'<td class="sc" style="color:#fff;border-color:#0f243e;">GRAND TOTAL ({total_sources} Sources)</td>'
        f'<td class="sc tc" style="color:#fff;border-color:#0f243e;">{total_raw}</td>'
        f'<td class="sc tc" style="color:#fff;border-color:#0f243e;">{total_excl}</td>'
        f'<td class="sc tc" style="color:#fff;border-color:#0f243e;">{total_merged}</td>'
        f'<td class="sc tc" style="color:#fff;border-color:#0f243e;">{unique_total} unique</td>'
        f'<td class="sc" style="color:#fff;border-color:#0f243e;">{total_sources - blocked_count} OK · {blocked_count} Blocked</td>'
        f"</tr>"
    )

    subtitle = escape(meta.get("subtitle", "CYBER THREAT INTELLIGENCE BRIEFING"))
    window_str = escape(meta["window"])
    access_note = escape(meta.get("access_note", ""))

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>{escape(meta.get("title", "Daily Cyber & Dark Web Threat Digest"))}</title>
<style>
body{{margin:0;padding:0;background:#f3f5f9;font-family:'Inter',-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;color:#0f172a}}
.pill{{display:inline-block;padding:2px 7px;border-radius:999px;font-size:10px;font-weight:700;letter-spacing:0.3px;vertical-align:middle;margin-right:4px}}
.lnk{{color:#1d4ed8;text-decoration:none;font-weight:600}}
.fc{{padding:9px 12px;margin:0 0 8px 0;border-radius:0 6px 6px 0;border-top:1px solid #d5dde8;border-right:1px solid #d5dde8;border-bottom:1px solid #d5dde8}}
.ft{{font-size:13.5px;font-weight:700;color:#0f172a;margin-bottom:3px;line-height:1.35}}
.ts{{font-size:11px;color:#475569;font-weight:400}}
.sm{{font-size:12.5px;color:#334155;line-height:1.45;margin:3px 0}}
.sr{{font-size:11.5px;color:#475569}}
.di{{padding:7px 0;border-bottom:1px solid #d5dde8}}
.dt{{font-size:13px;font-weight:700;color:#0f172a;line-height:1.35}}
.dn{{color:#64748b;margin-right:4px}}
.sh{{font-size:15px;font-weight:800;padding-bottom:4px;margin-bottom:10px}}
.sublbl{{font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:0.4px;margin-bottom:6px}}
.cb{{padding:5px 9px;font-size:12px;font-weight:700;margin:12px 0 4px 0;border-radius:0 4px 4px 0}}
.vc{{padding:6px 7px;border:1px solid #d5dde8;font-size:11px;color:#0f172a;vertical-align:top}}
.vh{{padding:7px;border:1px solid #0f243e;font-size:10.5px;text-align:left;text-transform:uppercase;letter-spacing:0.4px}}
.sg{{padding:6px 8px;border:1px solid #d5dde8;font-size:11px;font-weight:700;color:#0f243e;text-transform:uppercase;letter-spacing:0.4px}}
.sc{{padding:5px 7px;border:1px solid #d5dde8;font-size:11px;color:#0f172a}}
.tc{{text-align:center}}
.empty{{font-size:12.5px;color:#475569;margin:4px 0 8px 0}}
</style>
</head>
<body>
<table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="background:#f3f5f9;padding:16px 8px;">
<tr><td align="center">
<table role="presentation" width="760" cellspacing="0" cellpadding="0" style="width:760px;max-width:760px;background:#ffffff;border-radius:8px;overflow:hidden;border:1px solid #d5dde8;">
<tr><td style="background:#0f243e;padding:20px 24px;border-bottom:4px solid #c8102e;">
  <div style="font-size:11px;letter-spacing:1.2px;text-transform:uppercase;color:#93c5fd;font-weight:700;margin-bottom:4px;">CYBER THREAT INTELLIGENCE DASHBOARD &bull; {subtitle}</div>
  <div style="font-size:22px;font-weight:800;color:#ffffff;margin-bottom:6px;">{escape(meta.get("title", "Daily Cyber & Dark Web Threat Digest"))}</div>
  <div style="font-size:12px;color:#cbd5e1;"><b>Window:</b> {window_str} &nbsp;|&nbsp; <b>SANS ISC INFOCON:</b> {infocon_pill}</div>
</td></tr>
<tr><td style="padding:14px 24px 6px 24px;">
  <table role="presentation" width="100%" cellspacing="0" cellpadding="0"><tr>
    <td width="18.4%" style="background:#fff;border:1px solid #d5dde8;border-top:3px solid #60a5fa;border-radius:8px;padding:9px 6px;text-align:center;">
      <div style="font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;">Incidents</div>
      <div style="font-size:22px;font-weight:800;color:#0f172a;margin:2px 0;">{unique_total}</div>
      <div style="font-size:10px;color:#64748b;">{total_raw} Raw &rarr; {unique_total} Unique</div>
    </td>
    <td width="2%"></td>
    <td width="18.4%" style="background:#fff;border:1px solid #d5dde8;border-top:3px solid #ef4444;border-radius:8px;padding:9px 6px;text-align:center;">
      <div style="font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;">Hong Kong</div>
      <div style="font-size:22px;font-weight:800;color:#ef4444;margin:2px 0;">{hk_count}</div>
      <div style="font-size:10px;color:#64748b;">Direct Matches</div>
    </td>
    <td width="2%"></td>
    <td width="18.4%" style="background:#fff;border:1px solid #d5dde8;border-top:3px solid #3b82f6;border-radius:8px;padding:9px 6px;text-align:center;">
      <div style="font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;">Australia</div>
      <div style="font-size:22px;font-weight:800;color:#3b82f6;margin:2px 0;">{au_count}</div>
      <div style="font-size:10px;color:#64748b;">Direct Matches</div>
    </td>
    <td width="2%"></td>
    <td width="18.4%" style="background:#fff;border:1px solid #d5dde8;border-top:3px solid #f59e0b;border-radius:8px;padding:9px 6px;text-align:center;">
      <div style="font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;">Transportation</div>
      <div style="font-size:22px;font-weight:800;color:#f59e0b;margin:2px 0;">{td_count} / {ta_count}</div>
      <div style="font-size:10px;color:#64748b;">Direct / Adjacent</div>
    </td>
    <td width="2%"></td>
    <td width="18.4%" style="background:#fff;border:1px solid #d5dde8;border-top:3px solid #a855f7;border-radius:8px;padding:9px 6px;text-align:center;">
      <div style="font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;">CVEs / Advisories</div>
      <div style="font-size:22px;font-weight:800;color:#a855f7;margin:2px 0;">{cve_count}</div>
      <div style="font-size:10px;color:#64748b;">{kev_count} in CISA KEV</div>
    </td>
  </tr></table>
</td></tr>
<tr><td style="padding:6px 24px 4px 24px;">
  <div style="background:#f8fafc;border:1px solid #d5dde8;border-radius:6px;padding:8px 12px;font-size:11.5px;color:#334155;line-height:1.45;">
    <b>Enrichment &amp; Coverage:</b> {total_raw} raw items across {total_sources} sources ({blocked_count} blocked) &rarr; {total_excl} excluded &rarr; {total_merged} merged &rarr; <b>{unique_total} unique</b> ({len(cat_a)} Confirmed, {len(cat_b)} Malware/Vulns, {len(cat_c)} Unverified, {len(cat_d)} Research/Advisories). Enriched <b>{cve_count} CVEs</b> (<b>{kev_count} in CISA KEV</b>).
    {f'<br><span style="font-size:11px;color:#475569;"><i>{access_note}</i></span>' if access_note else ''}
  </div>
</td></tr>
{takeaways_html}
<tr><td style="padding:12px 24px 6px 24px;">
  <div class="sh" style="color:#ef4444;border-bottom:2px solid #ef4444;">1. Filtered Focus — Hong Kong ({hk_count} Direct)</div>
  {hk_html}
</td></tr>
<tr><td style="padding:10px 24px 6px 24px;">
  <div class="sh" style="color:#3b82f6;border-bottom:2px solid #3b82f6;">2. Filtered Focus — Australia ({au_count} Direct)</div>
  {au_html}
</td></tr>
<tr><td style="padding:10px 24px 6px 24px;">
  <div class="sh" style="color:#f59e0b;border-bottom:2px solid #f59e0b;">3. Filtered Focus — Transportation Industry ({td_count} Direct &middot; {ta_count} Adjacent)</div>
  <div class="sublbl" style="color:#b45309;">Direct Transportation ({td_count})</div>
  {td_html}
  {ta_html}
</td></tr>
<tr><td style="padding:10px 24px 6px 24px;">
  <div class="sh" style="color:#a855f7;border-bottom:2px solid #a855f7;">4. CVE / EPSS / KEV / CNVD Enrichment ({cve_count} CVEs &middot; {kev_count} in CISA KEV)</div>
  <table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="border-collapse:collapse;width:100%;">
    <thead><tr style="background:#0f243e;color:#ffffff;">
      <th class="vh">CVE / CNVD ID</th><th class="vh">Product &amp; Flaw</th><th class="vh">CVSS / CWE</th><th class="vh">EPSS (30d / %ile)</th><th class="vh">CISA KEV &amp; Exploitation</th><th class="vh">Recommended Action</th>
    </tr></thead>
    <tbody>{vuln_rows}</tbody>
  </table>
  {zeroday_html}
</td></tr>
<tr><td style="padding:12px 24px 6px 24px;">
  <div class="sh" style="color:#991b1b;border-bottom:2px solid #991b1b;">5. Ransomware Victims &amp; Leak-Site Activity ({rw_count} Items)</div>
  {rw_html}
</td></tr>
<tr><td style="padding:12px 24px 6px 24px;">
  <div class="sh" style="color:#0f243e;border-bottom:2px solid #0f243e;">6. Global Consolidated Digest ({unique_total} Unique Items)</div>
  <div class="cb" style="background:#fef2f2;border-left:4px solid #b91c1c;color:#991b1b;">A. Confirmed Breaches, Incidents &amp; Takedowns ({len(cat_a)})</div>
  {cat_a_html}
  <div class="cb" style="background:#faf5ff;border-left:4px solid #a855f7;color:#6b21a8;">B. Malware, Vulnerabilities &amp; Active Exploitation ({len(cat_b)})</div>
  {cat_b_html}
  <div class="cb" style="background:#f1f5f9;border-left:4px solid #475569;color:#334155;">C. Unverified Dark Web Leaks &amp; Access Sales ({len(cat_c)})</div>
  {cat_c_html}
  <div class="cb" style="background:#eff6ff;border-left:4px solid #1d4ed8;color:#1e40af;">D. Other Research, Advisories &amp; Platform Updates ({len(cat_d)})</div>
  {cat_d_html}
</td></tr>
<tr><td style="padding:12px 24px 16px 24px;">
  <div class="sh" style="color:#0f243e;border-bottom:2px solid #0f243e;">7. Cyber Intelligence Stat by Source ({total_sources} Sources)</div>
  <table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="border-collapse:collapse;width:100%;">
    <thead><tr style="background:#0f243e;color:#ffffff;">
      <th class="vh" style="text-align:left;">Source</th>
      <th class="vh tc">Raw</th>
      <th class="vh tc">Excluded</th>
      <th class="vh tc">Merged</th>
      <th class="vh tc">Unique (Excl.)</th>
      <th class="vh" style="text-align:left;">Status</th>
    </tr></thead>
    <tbody>{stats_rows}</tbody>
  </table>
</td></tr>
<tr><td style="background:#f8fafc;padding:14px 24px;border-top:1px solid #d5dde8;text-align:center;font-size:11.5px;color:#475569;">
  <div style="margin-bottom:4px;"><b>Interactive Web Dashboard:</b> <a href="{DASHBOARD_URL}" class="lnk">{DASHBOARD_URL}</a></div>
  <div style="font-size:11px;color:#64748b;"><b>darkweb-x-threat-digest</b> &bull; Cyber Intelligence Stat by Source ({total_sources} sources) &bull; Unverified dark web claims are explicitly labeled and do not constitute breach confirmation.</div>
</td></tr>
</table>
</td></tr>
</table>
</body>
</html>
"""


def main():
    parser = argparse.ArgumentParser(description="Render web-app-consistent <95 KB executive HTML digest email")
    parser.add_argument("--input", required=True, help="Path to structured digest JSON")
    parser.add_argument("--out", required=True, help="Path to output HTML file")
    parser.add_argument("--strict-size", action="store_true", help="Exit non-zero if HTML exceeds 100 KB")
    args = parser.parse_args()

    with open(args.input, "r", encoding="utf-8") as f:
        data = json.load(f)

    html = render_html(data)
    raw_bytes = html.encode("utf-8")
    with open(args.out, "wb") as f:
        f.write(raw_bytes)

    size_kb = len(raw_bytes) / 1024.0
    print(f"Rendered {args.out}: {len(raw_bytes)} bytes ({size_kb:.1f} KB)")
    if len(raw_bytes) > GMAIL_CLIP_BYTES:
        print(f"WARNING: Exceeds {GMAIL_CLIP_BYTES // 1024} KB — Gmail may clip this email!", file=sys.stderr)
        if args.strict_size:
            sys.exit(2)
    elif len(raw_bytes) > GMAIL_WARN_BYTES:
        print(f"NOTE: Approaching Gmail 102 KB clipping limit ({size_kb:.1f} KB).", file=sys.stderr)


if __name__ == "__main__":
    main()
