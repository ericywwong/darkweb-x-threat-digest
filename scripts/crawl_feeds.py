#!/usr/bin/env python3
"""
Fast RSS/Atom/JSON pre-pass collector for darkweb-x-threat-digest.

Fetches public feeds and APIs for sources that expose structured feeds so
browser subagents only need to crawl JS-heavy, X.com, or non-RSS sites.
No external dependencies required (Python 3.10+ stdlib only).

Usage:
  python3 scripts/crawl_feeds.py --hours 24 --out /tmp/feed_batch.json
"""

import argparse
import concurrent.futures
import email.utils
import json
import re
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone

HKT = timezone(timedelta(hours=8))
USER_AGENT = "Mozilla/5.0 (compatible; DarkwebThreatDigest/2.0; +https://github.com/ericywwong/darkweb-x-threat-digest)"

# Sources with reliable public RSS/Atom/JSON feeds.
# Each entry: (source_id, display_name, category, feed_url, filter_keywords_or_None)
# If filter_keywords is None, all items are cybersecurity-focused and kept as-is.
CYBER_KEYWORDS_EN = [
    "cyber", "hack", "breach", "ransomware", "malware", "phishing", "leak",
    "vulnerability", "cve-", "zero-day", "0-day", "exploit", "ddos", "outage",
    "scam", "fraud", "data theft", "extortion", "trojan", "spyware", "botnet",
    "backdoor", "credential", "infostealer", "pcpd", "acsc", "oaic", "cisa",
]
CYBER_KEYWORDS_ZH = [
    "黑客", "駭客", "網絡攻擊", "網路攻擊", "網攻", "資料外洩", "資料外泄",
    "勒索軟件", "勒索軟體", "私隱", "個資", "漏洞", "系統故障", "網絡安全",
    "資安", "釣魚", "詐騙", "入侵", "惡意軟件", "惡意軟體", "異常活動",
]

FEEDS = [
    # Official blog/news feeds mirroring X.com news accounts
    ("darkwebinformer", "Dark Web Informer (darkwebinformer.com; fallback @DarkWebInformer)", "x_mirror",
     "https://darkwebinformer.com/rss/", None),
    ("dailydarkweb", "Dark Web Intelligence (dailydarkweb.net; fallback @DailyDarkWeb)", "x_mirror",
     "https://dailydarkweb.net/feed/", None),
    ("cybersecuritynews", "Cyber Security News (cybersecuritynews.com; fallback @The_Cyber_News)", "x_mirror",
     "https://cybersecuritynews.com/feed/", None),
    ("thehackernews", "The Hacker News (RSS mirror of @TheHackersNews)", "x_mirror",
     "https://feeds.feedburner.com/TheHackersNews", None),
    ("bleepingcomputer", "BleepingComputer (RSS mirror of @BleepinComputer)", "x_mirror",
     "https://www.bleepingcomputer.com/feed/", None),
    ("gbhackers", "GBHackers News (RSS mirror of @gbhackers_news)", "x_mirror",
     "https://gbhackers.com/feed/", None),
    ("msftsecblog", "Microsoft Security Blog (RSS mirror of @MsftSecIntel)", "x_mirror",
     "https://www.microsoft.com/en-us/security/blog/feed/", None),
    ("thehackerwire", "The Hacker Wire (RSS mirror of @TheHackerWire)", "x_mirror",
     "https://thehackerwire.com/feed/", None),
    ("cisa", "CISA Cyber (cisa.gov; fallback @CISACyber)", "x_mirror",
     "https://www.cisa.gov/cybersecurity-advisories/all.xml", None),
    ("cccs", "Canadian Centre for Cyber Security (Atom mirror of @cybercentre_ca)", "x_mirror",
     "https://www.cyber.gc.ca/api/cccs/rss/v1/get?feed=alerts_advisories&lang=en", None),
    ("threatmon", "ThreatMon (threatmon.io; fallback @MonThreat)", "x_mirror",
     "https://threatmon.io/feed/", None),
    ("ransomlook", "RansomLook (ransomlook.io/recent)", "global",
     "https://www.ransomlook.io/rss.xml", None),
    ("ransomware_live", "Ransomware.live (ransomware.live & map/HKG)", "global",
     "https://www.ransomware.live/rss.xml", None),

    # Hong Kong web sources
    ("hkepc", "HKEPC (hkepc.com; fallback @hkepcmedia)", "hk",
     "https://www.hkepc.com/rss", CYBER_KEYWORDS_ZH + CYBER_KEYWORDS_EN),
    ("hkcert", "HKCERT", "hk",
     "https://www.hkcert.org/getrss/security-bulletin", None),
    ("govcert", "GovCERT.HK", "hk",
     "https://www.govcert.gov.hk/en/rss_security_alerts.xml", None),
    ("rthk_local", "RTHK News (Local)", "hk",
     "https://rthk.hk/rthk/news/rss/c_expressnews_clocal.xml", CYBER_KEYWORDS_ZH),
    ("rthk_finance", "RTHK News (Finance)", "hk",
     "https://rthk.hk/rthk/news/rss/c_expressnews_cfinance.xml", CYBER_KEYWORDS_ZH),
    ("unwire_hk", "Unwire.hk", "hk",
     "https://unwire.hk/feed/", CYBER_KEYWORDS_ZH + CYBER_KEYWORDS_EN),
    ("unwire_pro", "Unwire.pro", "hk",
     "https://unwire.pro/feed/", CYBER_KEYWORDS_ZH + CYBER_KEYWORDS_EN),
    ("scmp_tech", "SCMP (Tech)", "hk",
     "https://www.scmp.com/rss/36/feed", CYBER_KEYWORDS_EN),
    ("scmp_hk", "SCMP (Hong Kong)", "hk",
     "https://www.scmp.com/rss/2/feed", CYBER_KEYWORDS_EN),

    # Australian web sources
    ("abc_au", "ABC News Australia (Just In)", "au",
     "https://www.abc.net.au/news/feed/51120/rss.xml", CYBER_KEYWORDS_EN),
    ("itnews_au", "iTnews Australia", "au",
     "https://www.itnews.com.au/RSS/rss.ashx", CYBER_KEYWORDS_EN),
    ("itwire", "iTWire", "au",
     "https://itwire.com/rss", CYBER_KEYWORDS_EN),
    ("acsm", "Australian Cyber Security Magazine", "au",
     "https://australiancybersecuritymagazine.com.au/feed/", None),
    ("smh_tech", "Sydney Morning Herald (Tech)", "au",
     "https://www.smh.com.au/rss/technology.xml", CYBER_KEYWORDS_EN),

    # Global & Regional sources
    ("ithome", "iThome Taiwan (Security)", "global",
     "https://www.ithome.com.tw/rss", CYBER_KEYWORDS_ZH + CYBER_KEYWORDS_EN),
    ("sans_isc", "SANS Internet Storm Center (Diaries)", "global",
     "https://isc.sans.edu/rssfeed_full.xml", None),
]


def strip_html(text: str) -> str:
    if not text:
        return ""
    cleaned = re.sub(r"<[^>]+>", " ", text)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    return cleaned[:400]


def parse_date(raw: str):
    if not raw:
        return None
    raw = raw.strip()
    # Try RFC 2822 (RSS pubDate)
    try:
        dt = email.utils.parsedate_to_datetime(raw)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt.astimezone(timezone.utc)
    except Exception:
        pass
    # Try ISO 8601 (Atom updated/published)
    try:
        iso = raw.replace("Z", "+00:00")
        dt = datetime.fromisoformat(iso)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt.astimezone(timezone.utc)
    except Exception:
        pass
    return None


def matches_keywords(title: str, summary: str, keywords) -> bool:
    if keywords is None:
        return True
    haystack = f"{title} {summary}".lower()
    return any(kw.lower() in haystack for kw in keywords)


def fetch_url(url: str, timeout: int = 12) -> bytes:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "application/rss+xml, application/atom+xml, application/xml, text/xml, application/json, */*",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def fetch_infocon() -> dict:
    try:
        raw = fetch_url("https://isc.sans.edu/api/infocon?json", timeout=10)
        data = json.loads(raw.decode("utf-8", errors="replace"))
        return {"status": "ok", "infocon": str(data.get("status", "unknown")).upper()}
    except Exception as exc:
        return {"status": "error", "infocon": "UNKNOWN", "error": str(exc)}


def fetch_single_feed(entry, cutoff_utc: datetime) -> dict:
    src_id, name, cat, url, keywords = entry
    result = {
        "id": src_id,
        "source": name,
        "category": cat,
        "feed_url": url,
        "status": "ok",
        "items": [],
        "cutoff_verification": None,
        "error": None,
    }
    try:
        raw_bytes = fetch_url(url, timeout=14)
        root = ET.fromstring(raw_bytes)
    except urllib.error.HTTPError as exc:
        result["status"] = f"blocked_http_{exc.code}"
        result["error"] = f"HTTP {exc.code}: {exc.reason}"
        return result
    except Exception as exc:
        result["status"] = "error"
        result["error"] = str(exc)
        return result

    # Support RSS <item> and Atom <entry>
    entries = root.findall(".//item")
    is_atom = False
    if not entries:
        entries = root.findall(".//{http://www.w3.org/2005/Atom}entry")
        is_atom = True

    older_sample = None
    for node in entries:
        if is_atom:
            ns = "{http://www.w3.org/2005/Atom}"
            title = (node.findtext(f"{ns}title") or "").strip()
            link_el = node.find(f"{ns}link")
            link = (link_el.attrib.get("href", "") if link_el is not None else "").strip()
            pub_raw = node.findtext(f"{ns}published") or node.findtext(f"{ns}updated") or ""
            summary = strip_html(node.findtext(f"{ns}summary") or node.findtext(f"{ns}content") or "")
        else:
            title = (node.findtext("title") or "").strip()
            link = (node.findtext("link") or "").strip()
            pub_raw = (
                node.findtext("pubDate")
                or node.findtext("{http://purl.org/dc/elements/1.1/}date")
                or ""
            )
            summary = strip_html(node.findtext("description") or "")

        dt_utc = parse_date(pub_raw)
        if dt_utc is None:
            continue

        if dt_utc < cutoff_utc:
            if older_sample is None:
                older_sample = {
                    "title": title,
                    "published_hkt": dt_utc.astimezone(HKT).strftime("%Y-%m-%d %H:%M:%S +08:00"),
                }
            continue

        if not matches_keywords(title, summary, keywords):
            continue

        cves = sorted(set(re.findall(r"CVE-\d{4}-\d{4,7}", f"{title} {summary}", re.IGNORECASE)))
        result["items"].append({
            "title": title,
            "url": link,
            "published_utc": dt_utc.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "published_hkt": dt_utc.astimezone(HKT).strftime("%Y-%m-%d %H:%M:%S +08:00"),
            "summary": summary,
            "cves": [c.upper() for c in cves],
        })

    result["cutoff_verification"] = older_sample
    return result


def main():
    parser = argparse.ArgumentParser(description="Fast RSS/API pre-pass for darkweb-x-threat-digest")
    parser.add_argument("--hours", type=float, default=24.0, help="Lookback window in hours (default: 24)")
    parser.add_argument("--out", type=str, default="", help="Optional path to write JSON output")
    parser.add_argument("--workers", type=int, default=8, help="Concurrent HTTP workers (default: 8)")
    args = parser.parse_args()

    now_utc = datetime.now(timezone.utc)
    cutoff_utc = now_utc - timedelta(hours=args.hours)

    infocon = fetch_infocon()
    sources_out = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures = [pool.submit(fetch_single_feed, entry, cutoff_utc) for entry in FEEDS]
        for fut in futures:
            sources_out.append(fut.result())

    ok_count = sum(1 for s in sources_out if s["status"] == "ok")
    total_items = sum(len(s["items"]) for s in sources_out)
    all_cves = sorted({c for s in sources_out for item in s["items"] for c in item["cves"]})

    payload = {
        "generated_at_hkt": now_utc.astimezone(HKT).strftime("%Y-%m-%d %H:%M:%S +08:00"),
        "cutoff_hkt": cutoff_utc.astimezone(HKT).strftime("%Y-%m-%d %H:%M:%S +08:00"),
        "window_hours": args.hours,
        "sans_isc_infocon": infocon,
        "summary": {
            "feeds_total": len(sources_out),
            "feeds_ok": ok_count,
            "feeds_failed_or_blocked": len(sources_out) - ok_count,
            "raw_items_in_window": total_items,
            "cves_discovered": all_cves,
        },
        "sources": sources_out,
    }

    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=2)
        print(
            f"Saved {args.out} | INFOCON={infocon['infocon']} | "
            f"Feeds OK: {ok_count}/{len(sources_out)} | Items: {total_items} | CVEs: {len(all_cves)}"
        )
    else:
        print(json.dumps(payload, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
