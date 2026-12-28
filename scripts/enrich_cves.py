#!/usr/bin/env python3
"""
Deterministic CVE enrichment helper for darkweb-x-threat-digest.

Queries:
  1. CISA KEV JSON catalog (active exploitation, due date, ransomware use, BOD guidance)
  2. FIRST.org EPSS API (30-day exploitation probability & percentile)
  3. NVD REST API 2.0 (CVSS v4.0/v3.1/v3.0 scores & vectors, CWEs, description, references)

Usage:
  python3 scripts/enrich_cves.py CVE-2026-142748 CVE-2026-149118 --out /tmp/enriched.json
"""

import argparse
import json
import re
import time
import urllib.request
from datetime import datetime, timezone

USER_AGENT = "Mozilla/5.0 (compatible; DarkwebThreatDigest/2.0)"
KEV_URL = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
EPSS_URL = "https://api.first.org/data/v1/epss?cve={cves}"
NVD_URL = "https://services.nvd.nist.gov/rest/json/cves/2.0?cveId={cve}"


def fetch_json(url: str, timeout: int = 15) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8", errors="replace"))


def load_kev(cves: list[str]) -> tuple[dict, str]:
    try:
        data = fetch_json(KEV_URL, timeout=20)
        version = str(data.get("catalogVersion", "unknown"))
        wanted = set(cves)
        matched = {
            v["cveID"]: {
                "in_kev": True,
                "date_added": v.get("dateAdded"),
                "due_date": v.get("dueDate"),
                "known_ransomware_use": v.get("knownRansomwareCampaignUse"),
                "required_action": v.get("requiredAction"),
                "vendor_project": v.get("vendorProject"),
                "product": v.get("product"),
                "vulnerability_name": v.get("vulnerabilityName"),
            }
            for v in data.get("vulnerabilities", [])
            if v.get("cveID") in wanted
        }
        return matched, version
    except Exception as exc:
        return {"_error": str(exc)}, "error"


def load_epss(cves: list[str]) -> dict:
    if not cves:
        return {}
    try:
        data = fetch_json(EPSS_URL.format(cves=",".join(cves)), timeout=15)
        out = {}
        for row in data.get("data", []):
            epss_val = float(row.get("epss", 0.0))
            pct_val = float(row.get("percentile", 0.0))
            out[row["cve"].upper()] = {
                "epss": round(epss_val * 100.0, 2),
                "percentile": round(pct_val * 100.0, 2),
                "date": row.get("date"),
            }
        return out
    except Exception as exc:
        return {"_error": str(exc)}


def load_nvd_single(cve: str) -> dict:
    try:
        data = fetch_json(NVD_URL.format(cve=cve), timeout=15)
        vulns = data.get("vulnerabilities", [])
        if not vulns:
            return {"status": "not_found"}
        v = vulns[0]["cve"]
        desc = next(
            (d["value"] for d in v.get("descriptions", []) if d.get("lang") == "en"),
            "",
        )
        metrics = v.get("metrics", {})
        cvss = {}
        for key, label in [
            ("cvssMetricV40", "v4.0"),
            ("cvssMetricV31", "v3.1"),
            ("cvssMetricV30", "v3.0"),
        ]:
            if key in metrics and metrics[key]:
                m = metrics[key][0].get("cvssData", {})
                cvss[label] = {
                    "score": m.get("baseScore"),
                    "severity": m.get("baseSeverity"),
                    "vector": m.get("vectorString"),
                }
        cwes = list(
            dict.fromkeys(
                w["description"][0]["value"]
                for w in v.get("weaknesses", [])
                if w.get("description")
            )
        )
        refs = [r["url"] for r in v.get("references", [])[:5]]
        return {
            "status": "ok",
            "published": v.get("published"),
            "last_modified": v.get("lastModified"),
            "cvss": cvss,
            "cwes": cwes,
            "description": desc,
            "references": refs,
        }
    except Exception as exc:
        return {"status": "error", "error": str(exc)}


def normalize_cves(raw_list: list[str]) -> list[str]:
    seen = []
    for item in raw_list:
        for match in re.findall(r"CVE-\d{4}-\d{4,7}", item, re.IGNORECASE):
            cve = match.upper()
            if cve not in seen:
                seen.append(cve)
    return seen


def main():
    parser = argparse.ArgumentParser(description="Enrich CVEs via CISA KEV, FIRST EPSS, and NVD API 2.0")
    parser.add_argument("cves", nargs="+", help="One or more CVE IDs (e.g. CVE-2026-142748)")
    parser.add_argument("--out", type=str, default="", help="Optional output JSON path")
    parser.add_argument("--delay", type=float, default=0.7, help="Delay between NVD API calls in seconds")
    args = parser.parse_args()

    cves = normalize_cves(args.cves)
    kev_map, kev_version = load_kev(cves)
    epss_map = load_epss(cves)

    enriched = []
    for idx, cve in enumerate(cves):
        if idx > 0:
            time.sleep(args.delay)
        nvd = load_nvd_single(cve)
        kev_entry = kev_map.get(cve) or {"in_kev": False}
        epss_entry = epss_map.get(cve) or {"epss": None, "percentile": None, "date": None}
        enriched.append({
            "cve": cve,
            "nvd_url": f"https://nvd.nist.gov/vuln/detail/{cve}",
            "opencve_url": f"https://app.opencve.io/cve/{cve}",
            "nvd": nvd,
            "epss": epss_entry,
            "cisa_kev": kev_entry,
            "cnvd": {"id": None, "note": "Check via web search (site:cnvd.org.cn) or browser subagent"},
        })

    payload = {
        "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "cisa_kev_catalog_version": kev_version,
        "count": len(enriched),
        "kev_count": sum(1 for e in enriched if e["cisa_kev"].get("in_kev")),
        "vulnerabilities": enriched,
    }

    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=2)
        print(
            f"Saved {args.out} | Enriched {payload['count']} CVEs "
            f"({payload['kev_count']} in CISA KEV, catalog {kev_version})"
        )
    else:
        print(json.dumps(payload, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
