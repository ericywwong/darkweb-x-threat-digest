#!/usr/bin/env python3
"""
Compact 760px Executive HTML Email Renderer for darkweb-x-threat-digest.

Features:
  - Strict 1-to-1 KPI and section-header count parity (derived directly from arrays)
  - 3-bullet Executive Takeaways / Priority Actions callout below the KPI strip
  - Active Zero-Days / Unassigned CVEs sub-block under Section 4
  - Distinct "Blocked" / "Gated" status badges vs "0" in Section 6 (48-source table)
  - Compact HTML/CSS designed to stay well under Gmail's 102 KB clipping limit
    (warns if > 95 KB; fails if --strict-size and > 100 KB)

Usage:
  python3 scripts/render_digest_email.py --input digest.json --out digest_email.html
"""

import argparse
import json
import sys
from html import escape

DASHBOARD_URL = "https://ericywwong.github.io/darkweb-x-threat-digest/"
GMAIL_WARN_BYTES = 95 * 1024
GMAIL_CLIP_BYTES = 100 * 1024

BADGE_STYLES = {
    "CONFIRMED": "background:#dcfce7;color:#166534;",
    "REPORTED": "background:#fef3c7;color:#92400e;",
    "UNVERIFIED": "background:#fee2e2;color:#991b1b;",
    "ADVISORY": "background:#e0e7ff;color:#3730a3;",
    "KEV": "background:#dc2626;color:#ffffff;",
    "ZERO-DAY": "background:#991b1b;color:#ffffff;",
}

INFOCON_COLORS = {
    "GREEN": "#16a34a",
    "YELLOW": "#ca8a04",
    "ORANGE": "#ea580c",
    "RED": "#dc2626",
}


def render_badge(label: str) -> str:
    key = label.upper()
    style = BADGE_STYLES.get(key, "background:#e2e8f0;color:#1e293b;")
    text = "UNVERIFIED CLAIM" if key == "UNVERIFIED" else ("CISA KEV" if key == "KEV" else key)
    return f'<span class="bdg" style="{style}">{escape(text)}</span>'


def render_links(sources: list[dict]) -> str:
    return " · ".join(
        f'<a href="{escape(s["url"])}" class="lnk">{escape(s["label"])}</a>'
        for s in sources
    )


def render_focus_card(item: dict, border_color: str, bg_color: str) -> str:
    bdg = render_badge(item.get("status", "CONFIRMED"))
    return (
        f'<div class="fc" style="border-left:4px solid {border_color};background:{bg_color};">'
        f'<div class="ft">{bdg}{escape(item["title"])}</div>'
        f'<div class="ts">{escape(item["timestamp"])}</div>'
        f'<div class="sm">{escape(item["summary"])}</div>'
        f'<div class="sr"><b>Sources:</b> {render_links(item.get("sources", []))}</div>'
        f"</div>"
    )


def render_digest_row(num: int, item: dict) -> str:
    bdg = render_badge(item.get("status", "CONFIRMED"))
    return (
        f'<div class="di">'
        f'<div class="dt"><span class="dn">#{num}</span>{bdg}{escape(item["title"])}'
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

    # Strict 1-to-1 derived counts
    unique_total = len(cat_a) + len(cat_b) + len(cat_c) + len(cat_d)
    hk_count = len(hk_items)
    au_count = len(au_items)
    td_count = len(trans_direct)
    ta_count = len(trans_adjacent)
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
    infocon_bg = INFOCON_COLORS.get(infocon, "#475569")

    # Executive Takeaways Box
    takeaways_html = ""
    if takeaways:
        bullets = "".join(
            f'<li style="margin:3px 0;"><b>{escape(t["label"])}:</b> {escape(t["text"])}</li>'
            for t in takeaways
        )
        takeaways_html = (
            '<tr><td style="padding:10px 24px 4px 24px;">'
            '<div style="background:#f8fafc;border:1px solid #cbd5e1;border-left:4px solid #0f243e;border-radius:4px;padding:10px 14px;">'
            '<div style="font-size:12px;font-weight:800;color:#0f243e;text-transform:uppercase;letter-spacing:0.5px;margin-bottom:4px;">Executive Takeaways &amp; Priority Actions</div>'
            f'<ul style="margin:0;padding-left:18px;font-size:12.5px;color:#1e293b;line-height:1.45;">{bullets}</ul>'
            "</div></td></tr>"
        )

    # Filtered Focus Sections
    hk_html = (
        "".join(render_focus_card(i, "#c8102e", "#fff8f8") for i in hk_items)
        if hk_items else '<p class="empty">0 direct Hong Kong matches in this window.</p>'
    )
    au_html = (
        "".join(render_focus_card(i, "#1d4ed8", "#f0f6ff") for i in au_items)
        if au_items else '<p class="empty">0 direct Australia matches in this window.</p>'
    )
    td_html = (
        "".join(render_focus_card(i, "#d97706", "#fffbeb") for i in trans_direct)
        if trans_direct else '<p class="empty">0 direct Transportation matches in this window.</p>'
    )
    ta_html = ""
    if trans_adjacent:
        ta_cards = "".join(render_focus_card(i, "#f59e0b", "#fffdf5") for i in trans_adjacent)
        ta_html = (
            '<div style="border-top:2px dashed #f59e0b;margin:12px 0 8px 0;"></div>'
            f'<div class="sublbl" style="color:#b45309;">Adjacent / Travel &amp; Logistics ({ta_count})</div>'
            f"{ta_cards}"
        )

    # Section 4: Vulnerability Enrichment Table + Unassigned Zero-Days
    vuln_rows = ""
    for idx, v in enumerate(vulns):
        bg = "#ffffff" if idx % 2 == 0 else "#f8fafc"
        kev_cell = (
            f'<span style="color:#dc2626;font-weight:700;">YES (KEV)</span><br>{escape(v.get("kev_detail", ""))}'
            if v.get("in_kev") else escape(v.get("kev_detail", "Not in KEV"))
        )
        vuln_rows += (
            f'<tr style="background:{bg};">'
            f'<td class="vc"><a href="{escape(v["url"])}" style="color:#6d28d9;font-weight:700;text-decoration:none;">{escape(v["cve"])}</a></td>'
            f'<td class="vc">{escape(v["product"])}</td>'
            f'<td class="vc">{escape(v["cvss_cwe"])}</td>'
            f'<td class="vc">{escape(v["epss"])}</td>'
            f'<td class="vc">{kev_cell}</td>'
            f'<td class="vc">{escape(v.get("cnvd", "Not mapped"))}</td>'
            f'<td class="vc">{escape(v["action"])}</td>'
            f"</tr>"
        )

    zeroday_html = ""
    if zerodays:
        zd_items = "".join(
            f'<li style="margin:3px 0;">{render_badge("ZERO-DAY")}<b>{escape(z["name"])}</b> — '
            f'{escape(z["summary"])} [{render_links(z.get("sources", []))}]</li>'
            for z in zerodays
        )
        zeroday_html = (
            '<div style="margin-top:10px;background:#fef2f2;border:1px solid #fecaca;border-left:4px solid #991b1b;border-radius:4px;padding:8px 12px;">'
            f'<div style="font-size:11.5px;font-weight:800;color:#991b1b;text-transform:uppercase;margin-bottom:4px;">Active Zero-Days / Unassigned CVEs ({len(zerodays)})</div>'
            f'<ul style="margin:0;padding-left:18px;font-size:12px;color:#334155;line-height:1.45;">{zd_items}</ul>'
            "</div>"
        )

    # Section 5: Global Consolidated Digest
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

    # Section 6: 48-Source Statistics Table (with distinct Blocked badge vs 0)
    stats_rows = ""
    for grp in source_groups:
        stats_rows += (
            f'<tr style="background:#e2e8f0;"><td colspan="5" class="sg">{escape(grp["title"])}</td></tr>'
        )
        for idx, r in enumerate(grp["rows"]):
            bg = "#ffffff" if idx % 2 == 0 else "#f8fafc"
            acc = str(r.get("access_status", "ok")).lower()
            src_name = escape(r["source"])
            if acc == "blocked":
                raw_disp = '<span class="blk">Blocked</span>'
                src_note = f' <span class="sn">({escape(r["note"])})</span>' if r.get("note") else ""
            elif acc == "partial":
                raw_disp = str(r.get("raw", 0))
                src_note = f' <span class="sn">({escape(r.get("note", "partial"))})</span>'
            else:
                raw_disp = str(r.get("raw", 0))
                src_note = f' <span class="sn">({escape(r["note"])})</span>' if r.get("note") else ""

            stats_rows += (
                f'<tr style="background:{bg};">'
                f'<td class="sc">{src_name}{src_note}</td>'
                f'<td class="sc tc">{raw_disp}</td>'
                f'<td class="sc tc">{r.get("excl", 0)}</td>'
                f'<td class="sc tc">{r.get("merged", 0)}</td>'
                f'<td class="sc tc"><b>{escape(str(r.get("unique", "0 (0)")))}</b></td>'
                f"</tr>"
            )

    stats_rows += (
        f'<tr style="background:#0f243e;color:#ffffff;font-weight:700;">'
        f'<td class="sc" style="color:#fff;border-color:#0f243e;">GRAND TOTAL ({total_sources} Sources · {blocked_count} Blocked)</td>'
        f'<td class="sc tc" style="color:#fff;border-color:#0f243e;">{total_raw}</td>'
        f'<td class="sc tc" style="color:#fff;border-color:#0f243e;">{total_excl}</td>'
        f'<td class="sc tc" style="color:#fff;border-color:#0f243e;">{total_merged}</td>'
        f'<td class="sc tc" style="color:#fff;border-color:#0f243e;">{unique_total} unique</td>'
        f"</tr>"
    )

    subtitle = escape(meta.get("subtitle", "48-SOURCE THREAT INTELLIGENCE COLLECTION"))
    window_str = escape(meta["window"])
    access_note = escape(meta.get("access_note", ""))
    footer_note = escape(meta.get("footer_note", "Generated via SKILL.md"))

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>{escape(meta.get("title", "Daily Cyber & Dark Web Threat Digest"))}</title>
<style>
body{{margin:0;padding:0;background:#f1f5f9;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;color:#1e293b}}
.bdg{{display:inline-block;padding:1px 6px;border-radius:3px;font-size:10.5px;font-weight:700;vertical-align:middle;margin-right:4px}}
.lnk{{color:#1d4ed8;text-decoration:none;font-weight:600}}
.fc{{padding:9px 12px;margin:0 0 8px 0;border-radius:0 4px 4px 0;border-top:1px solid #e2e8f0;border-right:1px solid #e2e8f0;border-bottom:1px solid #e2e8f0}}
.ft{{font-size:13.5px;font-weight:700;color:#0f172a;margin-bottom:3px;line-height:1.35}}
.ts{{font-size:11px;color:#64748b;font-weight:400}}
.sm{{font-size:12.5px;color:#334155;line-height:1.45;margin:3px 0}}
.sr{{font-size:11.5px;color:#475569}}
.di{{padding:7px 0;border-bottom:1px solid #e2e8f0}}
.dt{{font-size:13px;font-weight:700;color:#0f172a;line-height:1.35}}
.dn{{color:#64748b;margin-right:4px}}
.sh{{font-size:15.5px;font-weight:800;padding-bottom:4px;margin-bottom:10px}}
.sublbl{{font-size:11.5px;font-weight:700;text-transform:uppercase;margin-bottom:6px}}
.cb{{padding:5px 9px;font-size:12.5px;font-weight:700;margin:12px 0 4px 0}}
.vc{{padding:6px 7px;border:1px solid #cbd5e1;font-size:11px;color:#1e293b;vertical-align:top}}
.vh{{padding:6px 7px;border:1px solid #5b21b6;font-size:11px;text-align:left}}
.sg{{padding:6px 9px;border:1px solid #cbd5e1;font-size:11.5px;font-weight:700;color:#0f243e}}
.sc{{padding:5px 8px;border:1px solid #cbd5e1;font-size:11px;color:#1e293b}}
.tc{{text-align:center}}
.sn{{color:#64748b;font-size:10.5px}}
.blk{{display:inline-block;padding:1px 5px;border-radius:3px;background:#fee2e2;color:#991b1b;font-size:10px;font-weight:700}}
.empty{{font-size:12.5px;color:#64748b;margin:4px 0 8px 0}}
</style>
</head>
<body>
<table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="background:#f1f5f9;padding:16px 8px;">
<tr><td align="center">
<table role="presentation" width="760" cellspacing="0" cellpadding="0" style="width:760px;max-width:760px;background:#ffffff;border-radius:6px;overflow:hidden;">
<tr><td style="background:#0f243e;padding:20px 24px;border-bottom:4px solid #c8102e;">
  <div style="font-size:11px;letter-spacing:1.1px;text-transform:uppercase;color:#93c5fd;font-weight:700;margin-bottom:4px;">{subtitle}</div>
  <div style="font-size:21px;font-weight:800;color:#ffffff;margin-bottom:6px;">{escape(meta.get("title", "Daily Cyber & Dark Web Threat Digest"))}</div>
  <div style="font-size:12px;color:#cbd5e1;"><b>Window:</b> {window_str} &nbsp;|&nbsp; <span style="display:inline-block;padding:2px 7px;border-radius:3px;background:{infocon_bg};color:#fff;font-size:11px;font-weight:700;">SANS ISC INFOCON: {infocon}</span></div>
</td></tr>
<tr><td style="padding:12px 24px;background:#f8fafc;border-bottom:1px solid #e2e8f0;font-size:12px;color:#334155;line-height:1.45;">
  <b>Deduplication Summary:</b> {total_raw} raw items across {total_sources} sources ({blocked_count} blocked) → {total_excl} excluded → {total_merged} merged → <b>{unique_total} unique items</b> ({len(cat_a)} Confirmed, {len(cat_b)} Malware/Vulns, {len(cat_c)} Unverified, {len(cat_d)} Research/Advisories). Enriched <b>{cve_count} CVEs</b> (<b>{kev_count} CISA KEV</b>).
  {f'<br><span style="font-size:11px;color:#64748b;"><i>{access_note}</i></span>' if access_note else ''}
</td></tr>
<tr><td style="padding:14px 24px 6px 24px;">
  <table role="presentation" width="100%" cellspacing="0" cellpadding="0"><tr>
    <td width="18.4%" style="background:#fff;border:1px solid #cbd5e1;border-top:4px solid #0f243e;border-radius:4px;padding:8px 6px;text-align:center;"><div style="font-size:20px;font-weight:800;color:#0f243e;">{unique_total}</div><div style="font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;">Unique Items</div></td>
    <td width="2%"></td>
    <td width="18.4%" style="background:#fff;border:1px solid #fecaca;border-top:4px solid #c8102e;border-radius:4px;padding:8px 6px;text-align:center;"><div style="font-size:20px;font-weight:800;color:#c8102e;">{hk_count}</div><div style="font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;">Hong Kong</div></td>
    <td width="2%"></td>
    <td width="18.4%" style="background:#fff;border:1px solid #bfdbfe;border-top:4px solid #1d4ed8;border-radius:4px;padding:8px 6px;text-align:center;"><div style="font-size:20px;font-weight:800;color:#1d4ed8;">{au_count}</div><div style="font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;">Australia</div></td>
    <td width="2%"></td>
    <td width="18.4%" style="background:#fff;border:1px solid #fde68a;border-top:4px solid #d97706;border-radius:4px;padding:8px 6px;text-align:center;"><div style="font-size:20px;font-weight:800;color:#d97706;">{td_count} / {ta_count}</div><div style="font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;">Transport (D/A)</div></td>
    <td width="2%"></td>
    <td width="18.4%" style="background:#fff;border:1px solid #ddd6fe;border-top:4px solid #7c3aed;border-radius:4px;padding:8px 6px;text-align:center;"><div style="font-size:20px;font-weight:800;color:#7c3aed;">{cve_count} / {kev_count}</div><div style="font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;">CVEs / KEVs</div></td>
  </tr></table>
</td></tr>
{takeaways_html}
<tr><td style="padding:12px 24px 6px 24px;">
  <div class="sh" style="color:#c8102e;border-bottom:2px solid #c8102e;">1. Filtered Focus — Hong Kong ({hk_count} Direct)</div>
  {hk_html}
</td></tr>
<tr><td style="padding:10px 24px 6px 24px;">
  <div class="sh" style="color:#1d4ed8;border-bottom:2px solid #1d4ed8;">2. Filtered Focus — Australia ({au_count} Direct)</div>
  {au_html}
</td></tr>
<tr><td style="padding:10px 24px 6px 24px;">
  <div class="sh" style="color:#d97706;border-bottom:2px solid #d97706;">3. Filtered Focus — Transportation Industry ({td_count} Direct · {ta_count} Adjacent)</div>
  <div class="sublbl" style="color:#92400e;">Direct Transportation ({td_count})</div>
  {td_html}
  {ta_html}
</td></tr>
<tr><td style="padding:10px 24px 6px 24px;">
  <div class="sh" style="color:#7c3aed;border-bottom:2px solid #7c3aed;">4. Vulnerability Enrichment — CVE / CVSS / EPSS / KEV / CNVD ({cve_count} CVEs · {kev_count} KEV)</div>
  <table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="border-collapse:collapse;width:100%;">
    <thead><tr style="background:#5b21b6;color:#ffffff;">
      <th class="vh">CVE ID</th><th class="vh">Product / Flaw</th><th class="vh">CVSS / CWE</th><th class="vh">EPSS</th><th class="vh">CISA KEV</th><th class="vh">CNVD</th><th class="vh">Patch / Action</th>
    </tr></thead>
    <tbody>{vuln_rows}</tbody>
  </table>
  {zeroday_html}
</td></tr>
<tr><td style="padding:12px 24px 6px 24px;">
  <div class="sh" style="color:#0f243e;border-bottom:2px solid #0f243e;">5. Global Consolidated Digest ({unique_total} Unique Items)</div>
  <div class="cb" style="background:#f0fdf4;border-left:4px solid #16a34a;color:#166534;">A. Confirmed Breaches, Incidents &amp; Takedowns ({len(cat_a)})</div>
  {cat_a_html}
  <div class="cb" style="background:#fef2f2;border-left:4px solid #dc2626;color:#991b1b;">B. Malware, Vulnerabilities &amp; Active Exploitation ({len(cat_b)})</div>
  {cat_b_html}
  <div class="cb" style="background:#fff7ed;border-left:4px solid #ea580c;color:#9a3412;">C. Unverified Dark Web Leaks &amp; Access Sales ({len(cat_c)})</div>
  {cat_c_html}
  <div class="cb" style="background:#eff6ff;border-left:4px solid #2563eb;color:#1e40af;">D. Other Research, Advisories &amp; Platform Updates ({len(cat_d)})</div>
  {cat_d_html}
</td></tr>
<tr><td style="padding:12px 24px 16px 24px;">
  <div class="sh" style="color:#0f243e;border-bottom:2px solid #0f243e;">6. Intelligence Statistics by Source (All {total_sources} Sources)</div>
  <table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="border-collapse:collapse;width:100%;">
    <thead><tr style="background:#0f243e;color:#ffffff;">
      <th class="sc" style="color:#fff;border-color:#0f243e;text-align:left;">Source</th>
      <th class="sc tc" style="color:#fff;border-color:#0f243e;">Raw</th>
      <th class="sc tc" style="color:#fff;border-color:#0f243e;">Excl.</th>
      <th class="sc tc" style="color:#fff;border-color:#0f243e;">Merged</th>
      <th class="sc tc" style="color:#fff;border-color:#0f243e;">Unique (Excl.)</th>
    </tr></thead>
    <tbody>{stats_rows}</tbody>
  </table>
</td></tr>
<tr><td style="background:#f1f5f9;padding:14px 24px;border-top:1px solid #cbd5e1;text-align:center;font-size:12px;color:#475569;">
  <div style="margin-bottom:4px;"><b>Interactive Web Dashboard:</b> <a href="{DASHBOARD_URL}" class="lnk">{DASHBOARD_URL}</a></div>
  <div style="font-size:11px;color:#64748b;">{footer_note}</div>
</td></tr>
</table>
</td></tr>
</table>
</body>
</html>
"""


def main():
    parser = argparse.ArgumentParser(description="Render compact <95 KB executive HTML digest email")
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
