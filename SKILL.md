---
name: darkweb-x-threat-digest
description: >-
  Collects, consolidates, deduplicates, enriches (CVE/CVSS/KEV/EPSS/CNVD), and
  filters cybersecurity and dark web threat intelligence published in the past
  24 hours from seventeen X.com / web-primary accounts (Dark Web Informer @DarkWebInformer,
  Dark Web Intelligence @DailyDarkWeb, Cyber Security News @The_Cyber_News, The
  Hacker News @TheHackersNews, BleepingComputer @BleepinComputer, Hackmanac
  @H4ckmanac, Cyber Threat Intelligence @gbhackers_news, Microsoft Threat
  Intelligence @MsftSecIntel, HKEPC @hkepcmedia, The Cyber Security Hub™
  @TheCyberSecHub, The Hacker Wire @TheHackerWire, CISA Cyber @CISACyber,
  Canadian Centre for Cyber Security @cybercentre_ca, The Darkweb News @TheDarkwebNews, ThreatMon @MonThreat, SecurityWeek @SecurityWeek, and Ransom-DB @Ransom_DB) plus eighteen Hong Kong
  web sources — HK01
  (https://www.hk01.com), HKEJ (https://www.hkej.com), HKCERT
  (https://www.hkcert.org), SCMP (https://www.scmp.com), The Standard
  (https://www.thestandard.com.hk), Hong Kong Free Press
  (https://hongkongfp.com), HKET (https://www.hket.com), Sing Tao Headline
  (https://www.stheadline.com), Oriental Daily (https://orientaldaily.on.cc),
  RTHK News (https://news.rthk.hk/rthk/ch), GovCERT.HK
  (https://www.govcert.gov.hk), PCPD (https://www.pcpd.org.hk), CyberDefender
  (https://cyberdefender.hk), HKMA (https://www.hkma.gov.hk), Cybersecurity.hk
  (https://www.cybersecurity.hk), Ming Pao (https://news.mingpao.com), Now News
  (https://news.now.com), and Unwire.hk / Unwire.pro (https://unwire.hk) — plus
  Symantec Threat Intelligence (https://www.security.com/threat-intelligence),
  iThome (https://www.ithome.com.tw), SANS ISC (https://isc.sans.edu), Nikkei
  Asia (https://asia.nikkei.com), Cyber Daily Australia
  (https://www.cyberdaily.au), Australian Cyber Security Magazine
  (https://australiancybersecuritymagazine.com.au), ABC News Australia
  (https://www.abc.net.au), ASD's ACSC (https://www.cyber.gov.au), iTnews
  Australia Security (https://www.itnews.com.au/technology/security), The
  Australian (https://www.theaustralian.com.au), The Daily Telegraph Australia
  (https://www.dailytelegraph.com.au), OAIC (https://www.oaic.gov.au), CISC
  (https://www.cisc.gov.au), Scamwatch (https://www.scamwatch.gov.au), AusCERT
  (https://auscert.org.au), APRA (https://www.apra.gov.au), CyberCX
  (https://cybercx.com.au), AFR (https://www.afr.com), SMH
  (https://www.smh.com.au), InnovationAus (https://www.innovationaus.com),
  iTWire (https://itwire.com), Reuters (https://www.reuters.com), Conflictly (https://www.conflictly.app/),
  RansomLook (https://www.ransomlook.io/recent), Ransomware.live (https://www.ransomware.live/, https://www.ransomware.live/map/HKG & https://www.ransomware.live/map/AUS), and Ransom-DB (https://www.ransom-db.com/), focusing on Hong Kong, Australia,
  and the Transportation industry, and emails the formatted HTML digest with
  per-source statistics to <recipient-email> via Gmail. Use when the user asks
  for a daily dark web / cyber threat digest, X.com + HK/AU
  news/HKCERT/GovCERT/ACSC cyber intel roundup, or Hong Kong / Australia /
  Transportation threat monitoring.
---

# Daily Cyber & Dark Web Threat Digest (X.com + HK Sources)

Automates collecting recent threat intelligence and cybersecurity incidents from **60 sources**: seventeen X (`x.com`) / web-primary accounts (**Dark Web Informer**, **Dark Web Intelligence**, **Cyber Security News**, **The Hacker News**, **BleepingComputer**, **Hackmanac**, **Cyber Threat Intelligence**, **Microsoft Threat Intelligence**, **HKEPC**, **The Cyber Security Hub™**, **The Hacker Wire**, **CISA Cyber**, **Canadian Centre for Cyber Security**, **The Darkweb News**, **ThreatMon**, **SecurityWeek**, and **Ransom-DB**), eighteen Hong Kong web sources (**HK01**, **HKEJ**, **HKCERT**, **SCMP**, **The Standard**, **HKFP**, **HKET**, **Sing Tao Headline**, **Oriental Daily**, **RTHK News**, **GovCERT.HK**, **PCPD**, **CyberDefender**, **HKMA**, **Cybersecurity.hk**, **Ming Pao**, **Now News**, and **Unwire.hk / Unwire.pro**), seventeen Australian web sources (**ASD's ACSC**, **OAIC**, **CISC**, **Scamwatch**, **AusCERT**, **APRA**, **CyberCX**, **Cyber Daily**, **Australian Cyber Security Magazine**, **iTnews Security**, **ABC News**, **The Australian**, **The Daily Telegraph**, **AFR**, **SMH**, **InnovationAus**, and **iTWire**), and eight global/regional sources (**Symantec Threat Intelligence**, **iThome**, **SANS ISC**, **Nikkei Asia**, **Reuters**, **Conflictly**, **RansomLook**, and **Ransomware.live**), consolidating and deduplicating across all sixty sources, enriching disclosed vulnerabilities, filtering for **Hong Kong**, **Australia**, and the **Transportation** sector, generating per-source intelligence statistics, and emailing the formatted HTML digest to `<recipient-email>` via Gmail.

## Target Sources

### X.com Accounts (17)
1. **Dark Web Informer** — `https://darkwebinformer.com/` (primary via RSS `https://darkwebinformer.com/rss/`; fallback: `@DarkWebInformer` `https://x.com/DarkWebInformer`)
2. **Dark Web Intelligence** — `https://dailydarkweb.net/` (primary via RSS `https://dailydarkweb.net/feed/`; fallback: `@DailyDarkWeb` `https://x.com/DailyDarkWeb`)
3. **Cyber Security News** — `https://cybersecuritynews.com/` (primary via RSS `https://cybersecuritynews.com/feed/`; fallback: `@The_Cyber_News` `https://x.com/The_Cyber_News`)
4. **The Hacker News** — `https://thehackernews.com/` (primary via RSS `https://feeds.feedburner.com/TheHackersNews`; fallback: `@TheHackersNews` `https://x.com/TheHackersNews`)
5. **BleepingComputer** — `https://www.bleepingcomputer.com/` (primary via RSS `https://www.bleepingcomputer.com/feed/` or built-in browser; fallback: `@BleepinComputer` `https://x.com/BleepinComputer`)
6. **Hackmanac** — `https://hackmanac.com/` (primary via built-in browser; fallback: `@H4ckmanac` `https://x.com/H4ckmanac`)
7. **Cyber Threat Intelligence** — `https://gbhackers.com/` (primary via RSS `https://gbhackers.com/feed/`; fallback: `@gbhackers_news` `https://x.com/gbhackers_news`)
8. **Microsoft Threat Intelligence** — `@MsftSecIntel` (`https://x.com/MsftSecIntel`)
9. **HKEPC** — `https://www.hkepc.com/` (primary via RSS `https://www.hkepc.com/rss`; fallback: `@hkepcmedia` `https://x.com/hkepcmedia`) (Hong Kong tech/cybersecurity news — filter for cybersecurity, data breaches, vulnerabilities, and major IT/system outages)
10. **The Cyber Security Hub™** — `@TheCyberSecHub` (`https://x.com/TheCyberSecHub`)
11. **The Hacker Wire** — `https://www.thehackerwire.com/` (primary via RSS `https://www.thehackerwire.com/feed/`; fallback: `@TheHackerWire` `https://x.com/TheHackerWire`)
12. **CISA Cyber** — `https://www.cisa.gov/` (primary via RSS `https://www.cisa.gov/cybersecurity-advisories/all.xml`; fallback: `@CISACyber` `https://x.com/CISACyber`) (Official U.S. CISA cybersecurity alerts, KEV additions, and advisories)
13. **Canadian Centre for Cyber Security** — `https://www.cyber.gc.ca/en` (primary via Atom/RSS `https://www.cyber.gc.ca/api/cccs/rss/v1/get?feed=alerts_advisories&lang=en`; fallback: `@cybercentre_ca` `https://x.com/cybercentre_ca`) (Official Canadian government cyber alerts, advisories, and threat guidance)
14. **The Darkweb News** — `https://thedarkwebnews.com/` (primary via built-in browser; fallback: `@TheDarkwebNews` `https://x.com/TheDarkwebNews`) (Dark web activity, ransomware, zero-days, malware, and data breach threat intelligence)
15. **ThreatMon** — `https://threatmon.io/` (primary via RSS `https://threatmon.io/feed/`; fallback: `@MonThreat` `https://x.com/MonThreat`) (Threat intelligence research, ransomware, dark web leaks, malware, and CVE advisories)
16. **SecurityWeek** — `https://securityweek.com/` (primary via built-in browser; fallback: `@SecurityWeek` `https://x.com/SecurityWeek`) (Enterprise cybersecurity news — ICS/OT security, vulnerabilities, zero-days, data breaches, and threat research)
17. **Ransom-DB** — `https://www.ransom-db.com/` (primary via built-in browser; fallback: `@Ransom_DB` `https://x.com/Ransom_DB`) (Live ransomware victim & dark web leak tracker — collect latest victim updates via built-in browser in Collector B, falling back to `@Ransom_DB` on X.com if Cloudflare challenges, flagging Hong Kong, Australia, Transportation, and major enterprise victims as unverified ransomware claims)

### Hong Kong Web Sources (18)
18. **HK01** — `https://www.hk01.com` (Traditional Chinese HK news — filtered for cybersecurity, data breaches, hacking, ransomware, and major IT/system outage incidents)
19. **HKEJ (信報)** — `https://www.hkej.com` (Traditional Chinese HK news — filtered for cybersecurity/breach/outage incidents; note paywalled articles if full text is restricted)
20. **HKCERT** — `https://www.hkcert.org` (Hong Kong Computer Emergency Response Team Coordination Centre — official Hong Kong security bulletins, vulnerability alerts, and threat advisories)
21. **SCMP (South China Morning Post)** — `https://www.scmp.com` (English HK/China news — filtered for cybersecurity/breach/outage incidents; capture headline/lead only if paywalled)
22. **The Standard** — `https://www.thestandard.com.hk` (English HK news — filtered for cybersecurity/breach/outage incidents)
23. **Hong Kong Free Press (HKFP)** — `https://hongkongfp.com` (English HK independent news — filtered for cybersecurity/breach/outage incidents)
24. **HKET (香港經濟日報)** — `https://www.hket.com` (Traditional Chinese HK business/local news — filtered for cybersecurity/breach/outage incidents; capture headline/lead only if paywalled)
25. **Sing Tao Headline (星島頭條)** — `https://www.stheadline.com` (Traditional Chinese HK news — filtered for cybersecurity/breach/outage incidents)
26. **Oriental Daily (東方日報 / on.cc)** — `https://orientaldaily.on.cc` (Traditional Chinese HK news — filtered for cybersecurity/breach/outage incidents)
27. **RTHK News (香港電台新聞)** — `https://news.rthk.hk/rthk/ch` (Traditional Chinese public broadcaster — filtered for cybersecurity/breach/outage incidents)
28. **GovCERT.HK** — `https://www.govcert.gov.hk` (Hong Kong Government CERT under Digital Policy Office — official technical security alerts, vulnerability advisories, and threat trend reports)
29. **PCPD (Office of the Privacy Commissioner for Personal Data)** — `https://www.pcpd.org.hk` (Official Hong Kong privacy regulator — media statements, data breach investigation reports, and compliance advisories)
30. **CyberDefender (守網者 — HKPF CSTCB)** — `https://cyberdefender.hk` (Hong Kong Police Force Cyber Security & Technology Crime Bureau — phishing, ransomware, account-hijack, and precision-scam alerts)
31. **HKMA (Hong Kong Monetary Authority)** — `https://www.hkma.gov.hk` (Banking regulator — press releases on fraudulent banking websites, fake apps, phishing alerts, and financial-sector cyber incidents)
32. **Cyber Security Information Portal (`cybersecurity.hk`)** — `https://www.cybersecurity.hk` (Joint DPO/HKPF/HKCERT portal — HK-wide security alerts, threat tips, and defense initiatives)
33. **Ming Pao (明報)** — `https://news.mingpao.com` (Traditional Chinese HK investigative news — filtered for cybersecurity breaches, API/data leaks, and regulatory developments)
34. **Now News (Now新聞)** — `https://news.now.com` (Traditional Chinese HK real-time news — filtered for HKPF CSTCB briefings, data breaches, and public/enterprise IT outages)
35. **Unwire.hk / Unwire.pro** — `https://unwire.hk` & `https://unwire.pro` (Traditional Chinese HK tech & enterprise IT media — filtered for HK data breach trackers, ransomware, and security advisories)

### Australian Web Sources (17)
36. **ASD's Australian Cyber Security Centre (ACSC / `cyber.gov.au`)** — `https://www.cyber.gov.au` (Official Australian government cybersecurity alerts, vulnerability advisories, threat reports, and critical-infrastructure mitigation guidance)
37. **OAIC (Office of the Australian Information Commissioner)** — `https://www.oaic.gov.au` (Notifiable Data Breaches regulator — official media releases, privacy determinations, and systemic breach advisories)
38. **CISC (Cyber and Infrastructure Security Centre — Home Affairs)** — `https://www.cisc.gov.au` (Critical infrastructure regulator under the SOCI Act — transport, rail, aviation, maritime, energy, and communications advisories)
39. **Scamwatch / National Anti-Scam Centre (ACCC)** — `https://www.scamwatch.gov.au` (Real-time consumer phishing, SMS smishing, and follow-on breach scam alerts)
40. **AusCERT** — `https://auscert.org.au` (Australian CERT — public security bulletins, vulnerability advisories, and major incident notices)
41. **APRA (Australian Prudential Regulation Authority)** — `https://www.apra.gov.au` (Financial-sector cyber regulator under CPS 234 — cyber resilience alerts and enforcement updates)
42. **CyberCX Intelligence** — `https://cybercx.com.au` (Leading Australian threat intelligence & incident response firm — ransomware, AI-assisted campaigns, and critical-infrastructure threat research)
43. **Cyber Daily (Australia)** — `https://www.cyberdaily.au` (Australian & APAC cybersecurity news — data breaches, ransomware claims, government/critical-infrastructure incidents, and threat advisories)
44. **Australian Cyber Security Magazine** — `https://australiancybersecuritymagazine.com.au` (Australian & APAC cybersecurity news, threat advisories, critical-infrastructure incidents, and regional breach reporting)
45. **iTnews Australia (Security)** — `https://www.itnews.com.au/technology/security` (Australian enterprise IT & cybersecurity news — breaches, ransomware, critical-infrastructure & transport/government IT incidents)
46. **ABC News Australia** — `https://www.abc.net.au` (Australian public broadcaster — filtered for cybersecurity, data breaches, hacking, ransomware, and major IT/system/critical-infrastructure outages across Australia & APAC)
47. **The Australian (Technology)** — `https://www.theaustralian.com.au/business/technology` (Australian national newspaper — focus on `/business/technology` for cybersecurity breaches, ransomware, and major outages; capture visible headline/lead only if paywalled)
48. **The Daily Telegraph (Australia)** — `https://www.dailytelegraph.com.au` (Australian NSW/national news — filtered for cybersecurity breaches, ransomware, and major IT/transport outages; capture visible headline/lead only if paywalled)
49. **Australian Financial Review (AFR)** — `https://www.afr.com` (Australian business/finance daily — filtered for ASX corporate cyberattacks, banking/transport breaches, and national cyber posture; capture visible headline/lead only if paywalled)
50. **The Sydney Morning Herald (SMH)** — `https://www.smh.com.au` (Australian investigative news — filtered for NSW/federal government, healthcare, retail, and transport cyber incidents; capture visible headline/lead only if paywalled)
51. **InnovationAus** — `https://www.innovationaus.com` (Australian government-tech & cybersecurity policy news — ASD/Home Affairs briefings, critical-infrastructure incidents, and national threat posture)
52. **iTWire** — `https://itwire.com` (Independent Australian IT & security news — non-paywalled coverage of local data breaches, telco/transport outages, and ransomware)

### Global & Regional Threat Intelligence & News Web Sources (8)
53. **Symantec Threat Intelligence (Security.com)** — `https://www.security.com/threat-intelligence` (Broadcom / Symantec Threat Hunter Team research blog — APT campaigns, ransomware, zero-days, and malware advisories)
54. **iThome (Taiwan)** — `https://www.ithome.com.tw` (Traditional Chinese cybersecurity & IT news — focus on `/security` for Greater China/APAC breaches, zero-days, ransomware, and vulnerability advisories)
55. **SANS Internet Storm Center (ISC)** — `https://isc.sans.edu` (Daily ISC Handler Diaries, INFOCON threat level, active exploitation/scanning spikes, and honeypot/malware analysis)
56. **Nikkei Asia** — `https://asia.nikkei.com` (English APAC business & tech news — filtered for cybersecurity, data breaches, hacking, ransomware, vulnerabilities, and major IT/system outages across Asia-Pacific, especially Hong Kong and Transportation; capture visible headline/lead only if paywalled)
57. **Reuters** — `https://www.reuters.com` (Global wire service — focus on `/technology/cybersecurity` and breaking global/APAC/HK/Australia/Transportation cyberattacks, state-sponsored intrusions, major data breaches, and critical-infrastructure outages; capture visible headline/lead only if gated)
58. **Conflictly** — `https://www.conflictly.app/` (Live OSINT & geopolitical monitoring map — filtered for cyberwarfare, state-sponsored cyberattacks, critical-infrastructure/transport disruptions, and breaking cyber incidents)
59. **RansomLook** — `https://www.ransomlook.io/recent` (Live ransomware group leak-site tracker — collect latest victim leaks from `/recent` via `https://www.ransomlook.io/rss.xml` or `/api/recent`, flagging Hong Kong, Australia, Transportation, and major enterprise victims as unverified ransomware claims)
60. **Ransomware.live** — `https://www.ransomware.live/`, `https://www.ransomware.live/map/HKG` (HK), & `https://www.ransomware.live/map/AUS` (AU) (Live global ransomware victim tracker with dedicated Hong Kong & Australia victim feeds — collect global victims via `https://www.ransomware.live/rss.xml`, HK victims via `https://api.ransomware.live/v2/countryvictims/HK`, and AU victims via `https://api.ransomware.live/v2/countryvictims/AU`)

### Vulnerability Enrichment Sources (Triggered on CVE / CVSS / KEV / EPSS / CNVD)
- **CISA KEV Catalog** — `https://www.cisa.gov/known-exploited-vulnerabilities-catalog`
- **FIRST.org EPSS (Exploit Prediction Scoring System)** — `https://www.first.org/epss` (API: `https://api.first.org/data/v1/epss?cve=<CVE>`)
- **OpenCVE** — `https://app.opencve.io/cve`
- **NVD (National Vulnerability Database)** — `https://nvd.nist.gov/vuln/search`
- **CNVD (China National Vulnerability Database)** — `https://www.cnvd.org.cn`

Default collection window: **past 24 hours** from current local time (or **past 4.5 hours** during scheduled 4-hourly rolling collection runs, with a 30-minute overlap buffer).

## Scheduled Rolling Collection & Daily Delivery Cadence

When running on the automated schedule:
- **Incremental Fast-Source Collection, Merge/Deduplicate & Live Dashboard Publish (`11:00`, `15:00`, `23:00`, `03:00` — `0 3,11,15,23 * * *` — NO Email):** Collect the past **4.5 hours** across the **30 high-frequency sources** using `scripts/crawl_feeds.py` + **2 concurrent built-in browser collectors** (Collector A + Collector B), save `batch_<HHMM>.json`, **merge and deduplicate all cached batches** for the current cycle, and push the updated `<YYYY-MM-DD>-live` entry in `web/src/data/digests.js` to GitHub after verifying `npm.cmd run build`.
- **Evening Full 60-Source Collection, Merge/Deduplicate & Live Dashboard Publish (`19:00` — `0 19 * * *` — NO Email):** Run `scripts/crawl_feeds.py` + **all 3 collectors** — Collector A (past 4.5h), Collector B (past 4.5h), and **Collector C (24 slow-moving/institutional web sources, past 12.5h)** — save `batch_1900.json`, merge & deduplicate all cached batches, and push to GitHub.
  - **Collector A — X.com (2 primary + RSS/web-primary fallbacks, every 4h):** `@MsftSecIntel`, `@TheCyberSecHub` (check `@DarkWebInformer`, `@DailyDarkWeb`, `@The_Cyber_News`, `@TheHackersNews`, `@BleepinComputer`, `@H4ckmanac`, `@gbhackers_news`, `@hkepcmedia`, `@TheHackerWire`, `@CISACyber`, `@cybercentre_ca`, `@TheDarkwebNews`, `@MonThreat`, `@SecurityWeek`, or `@Ransom_DB` on X.com only as fallback if their primary site/RSS fails).
  - **Collector B — High-frequency web (17, every 4h):** HKCERT, GovCERT.HK (`/en/`), HK01, HKEJ, RTHK, SCMP, Unwire.hk, Ming Pao, ACSC, Cyber Daily, ACSM, iTnews, ABC News (`/news/justin`), iThome (`/rss`), SANS ISC (+ INFOCON), Reuters, Conflictly.
  - **Collector C — Slow-moving / institutional web (24, `19:00` & `07:00` only):** PCPD, CyberDefender, HKMA, Cybersecurity.hk, HKET, Sing Tao Headline, Oriental Daily, The Standard, HKFP, Now News, OAIC, CISC, Scamwatch, AusCERT, APRA, CyberCX, The Australian (`/business/technology`), The Daily Telegraph, AFR, SMH, InnovationAus, iTWire, Symantec Threat Intelligence, Nikkei Asia.
  - If a source fails to load or is gated by a CAPTCHA / Cloudflare check / WAF block / paywall in the built-in browser, record it as blocked in the batch JSON and continue (never bypass, and do not fall back to desktop Chrome / `chrome-devtools` MCP).
- **Final Full 60-Source Collection, Merge, Enrichment, HTML Email & GitHub Publish (Daily at `07:00 AM` — `0 7 * * *`):** Run `scripts/crawl_feeds.py` + **all 3 collectors** (Collector A + B past 4.5h; Collector C past 12.5h), load all cached batches from `scratch/daily_cache/<today>/`, merge and deduplicate across the full 24-hour cycle and all 60 sources, enrich all disclosed CVE/CNVD/CVSS/KEV/EPSS indicators, filter for **Hong Kong**, **Australia**, and **Transportation**, compile the **60-source statistics table**, email the formatted HTML briefing to `<recipient-email>`, and replace `<today>-live` with the final `<today>` edition in `web/src/data/digests.js` and push to GitHub.

## Steps

### 1. Fast RSS/API Pre-Pass & Browser Engine Selection (Remote-Agent Compatible)

1. **Fast RSS/API Pre-Pass (`scripts/crawl_feeds.py`):** Before launching browser subagents, run `python3 scripts/crawl_feeds.py --hours <24|4.5> --out <scratch_path>/feed_batch.json` to collect SANS ISC `INFOCON` status plus all RSS/Atom-accessible sources (including HKCERT, GovCERT.HK, RTHK, Unwire.hk/pro, SCMP, iThome, SANS ISC Diaries, ABC News AU, iTnews AU, iTWire, ACSM, SMH, and official RSS/Atom mirrors of `@TheHackersNews`, `@BleepinComputer`, `@gbhackers_news`, `@MsftSecIntel`, `@TheHackerWire`, and `@cybercentre_ca`). Any feed that fails or returns HTTP 403 falls through to the browser subagents.
2. **Built-in `browser` Subagent (Fallback for Failed HTTP/RSS & JS/X.com Sources):** Whenever `scripts/crawl_feeds.py` / `crawl_feeds.mjs` fails on a source (`fallbackToBrowser`) or a source requires JS/X.com rendering, use the built-in `browser` subagent (`Model: "flash"`) — **cap concurrency to 2–3 parallel subagents** (never 5 simultaneously, and never open giant `/news-sitemap.xml` files directly in DOM). **MANDATORY:** Explicitly instruct every `browser` subagent prompt to use **ONLY Antigravity's built-in browser tools** and **NEVER call any `mcp_chrome_devtools_*` / `chrome-devtools` MCP tools**. On remote agents without interactive browser sign-in, X.com caps unauthenticated profile views at 5 posts; running the 4-hourly rolling cadence (`4.5h` window) mitigates this naturally.
3. **No Desktop Chrome / `chrome-devtools` Fallback:** Do **not** fall back to `chrome-devtools` MCP or a local desktop Chrome session. If a source returns an HTTP 403 / WAF block, CAPTCHA, Cloudflare challenge, or paywall in the built-in browser, never attempt to bypass it — use the sanctioned web-search fallback in Step 3.15 if needed, and mark the source with a distinct `Blocked` status in the batch JSON and source statistics table.

### 2. Collect X.com Posts from the Past 24 Hours

For each target account (`@MsftSecIntel` and `@TheCyberSecHub`; plus `@DarkWebInformer` / `@DailyDarkWeb` / `@The_Cyber_News` / `@TheHackersNews` / `@BleepinComputer` / `@H4ckmanac` / `@gbhackers_news` / `@hkepcmedia` / `@TheHackerWire` / `@CISACyber` / `@cybercentre_ca` / `@TheDarkwebNews` / `@MonThreat` / `@SecurityWeek` / `@Ransom_DB` only as fallback if primary `https://darkwebinformer.com/`, `https://dailydarkweb.net/`, `https://cybersecuritynews.com/`, `https://thehackernews.com/`, `https://www.bleepingcomputer.com/`, `https://hackmanac.com/`, `https://gbhackers.com/`, `https://www.hkepc.com/`, `https://www.thehackerwire.com/`, `https://www.cisa.gov/`, `https://www.cyber.gc.ca/en`, `https://thedarkwebnews.com/`, `https://threatmon.io/`, `https://securityweek.com/`, or `https://www.ransom-db.com/` fails) not already fully covered by its official RSS/Atom mirror in `scripts/crawl_feeds.py`:

1. Open the account's profile and inspect the **Posts** tab chronologically.
2. Skip pinned posts if they are older than the 24-hour cutoff.
3. Scroll down until you pass the 24-hour cutoff, recording the first post older than 24 hours as cutoff verification (or note if unauthenticated X.com capped the view at 5 posts).
4. For every post within the 24-hour window, collect:
   - Exact timestamp (note: X's DOM may omit `<time datetime>` tags; decode exact UTC timestamps from the post's Snowflake ID or read the status detail page when needed)
   - Full text (expand "Show more" if truncated)
   - Post permalink URL
   - Post type (original post, thread self-reply, quote post, repost, or subscribers-only/paywalled)

### 3. Collect Cybersecurity Incidents & Advisories from Web Sources (Past 24 Hours)

1. Collect across the remaining web sources (not already covered with `status: "ok"` by `scripts/crawl_feeds.py`) using the **built-in `browser` subagent** (capped at **2–3 concurrent subagents**; never open huge `/news-sitemap.xml` files directly in DOM):
   - **Web Batch A — HK Official, CERT & Local News (10 sites):** `https://www.hkcert.org`, `https://www.govcert.gov.hk`, `https://www.pcpd.org.hk`, `https://cyberdefender.hk`, `https://www.hkma.gov.hk`, `https://www.cybersecurity.hk`, `https://www.hk01.com`, `https://www.hkej.com`, `https://www.hket.com`, `https://www.stheadline.com`
   - **Web Batch B — HK News, Tech Media & Regional TI (10 sites):** `https://orientaldaily.on.cc`, `https://news.rthk.hk/rthk/ch`, `https://www.scmp.com`, `https://www.thestandard.com.hk`, `https://hongkongfp.com`, `https://news.mingpao.com`, `https://news.now.com`, `https://unwire.hk` (and `https://unwire.pro`), `https://www.ithome.com.tw`, `https://www.security.com/threat-intelligence`
   - **Web Batch C — Australia Official, CERT, Critical Infra & Security Media (10 sites):** `https://www.cyber.gov.au`, `https://www.oaic.gov.au`, `https://www.cisc.gov.au`, `https://www.scamwatch.gov.au`, `https://auscert.org.au`, `https://www.apra.gov.au`, `https://cybercx.com.au`, `https://www.cyberdaily.au`, `https://australiancybersecuritymagazine.com.au`, `https://www.itnews.com.au/technology/security`
   - **Web Batch D — Australia News & Global/APAC TI/News (11 sites):** `https://www.abc.net.au`, `https://www.theaustralian.com.au/business/technology`, `https://www.dailytelegraph.com.au`, `https://www.afr.com`, `https://www.smh.com.au`, `https://www.innovationaus.com`, `https://itwire.com`, `https://isc.sans.edu`, `https://asia.nikkei.com`, `https://www.reuters.com`, `https://www.conflictly.app/`
2. **Traditional Chinese HK News & Tech Media (`HK01`, `HKEJ`, `HKET`, `Sing Tao Headline`, `Oriental Daily`, `RTHK`, `Ming Pao`, `Now News`, `Unwire.hk / Unwire.pro`):** Check their latest/tech/business/local news and search each site for cybersecurity-related terms (e.g., `黑客`, `網絡攻擊`, `資料外洩`, `資料外泄`, `勒索軟件`, `私隱外洩`, `系統故障`, `網攻`) published within the **past 24 hours** (HKT / +08:00). Exclude general non-cyber crime, market commentary, entertainment, or lifestyle stories; keep only cybersecurity breaches, cyberattacks, ransomware, vulnerabilities, major IT/system outages, or cyber-enabled fraud affecting organizations/infrastructure (especially Hong Kong entities and Transportation/MTR/aviation/logistics). Note if an article (e.g., on HKEJ or HKET) is paywalled (capture headline/lead only; never attempt to bypass paywalls).
3. **English HK News (`SCMP`, `The Standard`, `HKFP`):** Check their Hong Kong / Tech / Business sections and search each site for cybersecurity-related terms (e.g., `cyberattack`, `data breach`, `hack`, `ransomware`, `leak`, `system outage`, `PCPD`) published within the **past 24 hours** (HKT / +08:00). Keep only cybersecurity breaches, cyberattacks, ransomware, vulnerabilities, and major IT/system outages. Note if an SCMP article is paywalled (capture visible headline, timestamp, URL, and lead/snippet only; never attempt to bypass paywalls).
4. **HK Official CERT, Police & Regulators (`HKCERT`, `GovCERT.HK`, `PCPD`, `CyberDefender`, `HKMA`, `Cybersecurity.hk`):** Check the latest **Security Bulletins**, **Security Alerts / Advisories**, **Media Statements**, **Press Releases (fraudulent websites/apps/cyber incidents)**, and **News** published within the **past 24 hours** (HKT / +08:00). Collect title, publish date/time, risk/severity level (if shown), affected organizations/products/CVEs, permalink URL, and concise summary.
5. **Symantec Threat Intelligence (`https://www.security.com/threat-intelligence`):** Check the latest threat intelligence research posts published within the **past 24 hours**. Collect title, publish date/time, threat actor / malware family, targeted sectors/regions, any disclosed CVEs/IOCs, permalink URL, and concise summary.
6. **iThome (`https://www.ithome.com.tw` / `https://www.ithome.com.tw/security`):** Check the latest cybersecurity news articles published within the **past 24 hours** (+08:00). Collect publish date/time, original Traditional Chinese title + English summary/translation, affected organizations/products/CVEs, permalink URL, and confirmation status.
7. **SANS Internet Storm Center (`https://isc.sans.edu`):** Check the current **INFOCON** status and latest **ISC Handler Diaries** published within the **past 24 hours**. Collect title, publish date/time, observed exploits/CVEs/malware/scanning trends, permalink URL, and concise summary.
8. **Nikkei Asia (`https://asia.nikkei.com`):** Check the Business / Tech / Politics sections and search for cybersecurity-related terms (e.g., `cyberattack`, `data breach`, `hack`, `ransomware`, `leak`, `system outage`) published within the **past 24 hours**. Keep only cybersecurity breaches, cyberattacks, ransomware, vulnerabilities, and major IT/system outages (especially across APAC, Hong Kong, and Transportation). Capture visible headline, timestamp, URL, and lead/snippet only if paywalled; never attempt to bypass paywalls.
9. **Cyber Daily Australia (`https://www.cyberdaily.au`):** Check the latest security/breach/government/critical-infrastructure news published within the **past 24 hours**. Collect title, publish date/time, affected organizations/products/CVEs, permalink URL, confirmation status, and concise summary.
10. **Australian Cyber Security Magazine (`https://australiancybersecuritymagazine.com.au`):** Check the latest cybersecurity news, breach reports, and threat advisories published within the **past 24 hours**. Collect title, publish date/time, affected organizations/products/CVEs, permalink URL, confirmation status, and concise summary.
11. **ABC News Australia (`https://www.abc.net.au`):** Check `/news` (especially Technology, Business, Australia, and cyberattack/data breach topics) and search for cybersecurity-related terms (e.g., `cyberattack`, `data breach`, `hack`, `ransomware`, `outage`) published within the **past 24 hours**. Keep only cybersecurity breaches, cyberattacks, ransomware, vulnerabilities, and major IT/system outages.
12. **Australian Official Agencies, CERTs & Threat Research (`ASD's ACSC`, `OAIC`, `CISC`, `Scamwatch`, `AusCERT`, `APRA`, `CyberCX`):** Check the latest **Alerts**, **Advisories**, **Media Releases**, **Bulletins**, and **Threat Research** published within the **past 24 hours**. Collect title, publish date/time, severity/threat status, affected organizations/sectors/products/CVEs, permalink URL, and concise mitigation summary.
13. **Australian Tech & News Media (`Cyber Daily`, `ACSM`, `iTnews Security`, `ABC News`, `The Australian`, `The Daily Telegraph`, `AFR`, `SMH`, `InnovationAus`, `iTWire`):** Check their latest cybersecurity/tech/business/national sections and search for cybersecurity-related terms (`cyberattack`, `data breach`, `hack`, `ransomware`, `outage`) published within the **past 24 hours**. Keep only cybersecurity breaches, cyberattacks, ransomware, vulnerabilities, and major IT/system/transport outages. Capture visible headline, timestamp, URL, and lead/snippet only if paywalled; never bypass paywalls or anti-bot checks.
14. **Reuters (`https://www.reuters.com`) & Conflictly (`https://www.conflictly.app/`):** Check Reuters `/technology/cybersecurity` for breaking cybersecurity, data breach, hacking, ransomware, and critical-infrastructure/transport outage stories, and filter **Conflictly**'s live OSINT/geopolitical feed strictly for cyberwarfare, state-sponsored cyberattacks, critical-infrastructure/transport disruptions, and breaking cyber incidents published within the **past 24 hours** (exclude purely kinetic military/geopolitical events without a cyber or transport-disruption nexus). Capture visible headline, timestamp, URL, and lead/snippet only if gated; never bypass paywalls or anti-bot checks.
15. **Blocked / Gated Sources Handling & Sanctioned Search Fallback:** If any web source returns an HTTP 403 / 401 / 567 edge WAF block, CAPTCHA, Cloudflare/DataDome challenge, HTTP/2 error, or paywall in the built-in browser subagent (e.g., **PCPD**, **Scamwatch**, **Reuters**, **InnovationAus**, **HKFP**, **Ming Pao**, **ACSC** subpages, or paywalled outlets), do **not** fall back to `chrome-devtools` MCP and never solve or bypass CAPTCHAs, WAFs, or paywalls. Instead, optionally run a targeted web search (`site:<domain>` with cybersecurity keywords for the past 24 hours) to check for publicly indexed headlines/URLs, and always record the source with a distinct `Blocked` (or `Partial`) status badge in the batch JSON and source statistics table rather than a plain `0`.
16. For each matching item across all forty-one web sources within the 24-hour window, record the exact publish timestamp (+08:00), title (with English summary/translation for Chinese headlines), article/bulletin URL, affected organization/product/sector, and confirmation status, plus the first older item as cutoff verification.

### 4. Consolidate and Deduplicate Across All Sources

1. **Drop noise:** Exclude repetitive promotional/pricing thread self-replies on X (e.g., subscription links, sponsored webinar promos), merge source-link self-replies into their parent post, and exclude non-cybersecurity articles from all HK, Australian, APAC, and global news sites (and non-cyber kinetic events on Conflictly).
2. **Merge cross-source duplicates:** When multiple sources (across the 13 X.com accounts, 18 HK web sources, 17 Australian web sources, and 6 global/regional web sources) cover the same incident or vulnerability, combine them into a single entry—preserving the richest technical details (CVEs, CISA KEV deadlines, HKCERT/GovCERT/ACSC/AusCERT risk ratings, SANS ISC telemetry, patched versions, analyst assessments, local HK/AU/APAC reporting) and linking all source posts/articles/bulletins.
3. **Merge intra-account duplicates:** Merge quote-post follow-ups (e.g., seizure videos) and subscribers-only/paywalled counterparts with their main public post.
4. **Categorize** unique items clearly:
   - **Confirmed Breaches, Incidents & Takedowns**
   - **Malware, Vulnerabilities & Active Exploitation**
   - **Unverified Dark Web Leaks & Access Sales** (always label unverified claims explicitly)
   - **Other Research & Platform Updates**

### 5. Enrich Vulnerability Indicators (CVE, CVSS, KEV, EPSS, CNVD) & Unassigned Zero-Days

Whenever any collected intelligence item discloses a **CVE ID**, **CNVD ID**, or **CVSS / KEV / EPSS** indicator:

1. Run `python3 scripts/enrich_cves.py <CVE-1> <CVE-2> ... --out <scratch_path>/enriched_cves.json` to deterministically query:
   - **CISA KEV Catalog** (`https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json`): verify whether the CVE is listed in KEV, and capture Date Added, Remediation Due Date, Known Ransomware Campaign Use, and Required Action.
   - **FIRST.org EPSS** (`https://api.first.org/data/v1/epss?cve=<CVE>`): retrieve the latest 30-day exploitation probability score (`epss`, e.g., `99.84%`), percentile rank (`percentile`), and scoring date.
   - **NVD REST API 2.0** (`https://services.nvd.nist.gov/rest/json/cves/2.0?cveId=<CVE>`): retrieve official NIST CVSS v3.1/v4.0 metrics and vector strings, CWE mappings, and official vendor advisory/patch references (cross-check **OpenCVE** `https://app.opencve.io/cve` if needed).
2. Check **CNVD** (`https://www.cnvd.org.cn`) via web search (`site:cnvd.org.cn "<CVE>"`) or the built-in `browser` subagent for mapped CNVD ID, CNVD severity rating, Chinese/regional vendor advisories, and remediation notes when reachable (do NOT use background `fetch()` POST calls, which trigger Jiasule HTTP 521, and do not fall back to `chrome-devtools` MCP). If CNVD presents an image CAPTCHA, HTTP 521, or is unreachable, note it and continue without attempting to solve or bypass the CAPTCHA.
3. **Active Zero-Days / Unassigned CVEs:** When critical actively exploited or public-PoC vulnerabilities lack a CVE ID yet (e.g., named exploit chains or researcher-disclosed critical advisories), also list them in the **Active Zero-Days / Unassigned CVEs** callout directly beneath the Section 4 CVE table so leadership and SOC teams see them immediately.
4. Embed these enriched technical details (CVE/CNVD ID, CVSS score & vector, **EPSS score & percentile**, CISA KEV status & due date, affected products/CPEs, and fixed/patched versions or mitigations) directly under the corresponding incident in both the chat report and the Gmail HTML digest.

### 6. Filter for Hong Kong, Australia, and the Transportation Industry

Produce a dedicated filtered section highlighting:

1. **Hong Kong:** Any incident mentioning Hong Kong, HK-based organizations, government agencies, infrastructure, or HK residents/customers (including relevant reports from HKEPC `@hkepcmedia` and all 18 HK web sources: HK01, HKEJ, HKET, Sing Tao Headline, Oriental Daily, RTHK, SCMP, The Standard, HKFP, HKCERT, GovCERT.HK, PCPD, CyberDefender, HKMA, Cybersecurity.hk, Ming Pao, Now News, and Unwire.hk/Unwire.pro). If none are found, explicitly state that **0 direct Hong Kong matches** were found, and optionally add a brief regional Asia note if a major campaign broadly targets Asia.
2. **Australia:** Any incident, advisory, or dark web claim mentioning Australia, Australian organizations, federal/state government agencies, critical infrastructure, or Australian residents/customers (including relevant reports from all 17 Australian web sources: ASD's ACSC, OAIC, CISC, Scamwatch, AusCERT, APRA, CyberCX, Cyber Daily, ACSM, iTnews Security, ABC News, The Australian, The Daily Telegraph, AFR, SMH, InnovationAus, iTWire, plus global/X.com sources). If none are found, explicitly state that **0 direct Australia matches** were found.
3. **Transportation Industry (Direct Matches):** Incidents targeting airlines/aviation, maritime/ports/shipping, rail/metro/public transit, road freight/logistics, or air freight/cargo infrastructure.
4. **Adjacent / Tangentially Related (Optional Sub-section):** Briefly list nearby sectors when relevant—such as aerospace, international travel/immigration passport systems, transport infrastructure engineering, automotive, or driver licensing/parking—clearly separated from direct Transportation matches.

### 7. Generate Intelligence Statistics by Source

After deduplication, vulnerability enrichment, and filtering (and before composing the email), compile an **Intelligence Statistics by Source** summary to append **at the end of the email**:

1. **Per-Source Breakdown** (for every configured source—including sources with `0` items in the window):
   - **Raw items collected** (within the 24-hour window)
   - **Noise / promos / paywalled stubs excluded**
   - **Duplicates merged** (overlap with other sources or follow-up posts)
   - **Unique incidents covered** (count of deduplicated incidents referencing this source, noting how many were exclusive to it)
2. **Overall Totals & Category Breakdown:**
   - Total raw items → total excluded → total duplicates merged → final unique items
   - Breakdown by category (Confirmed Breaches/Incidents, Malware/Vulnerabilities/Active Exploitation, Unverified Dark Web Claims, Other Research/Platform Updates)
   - Vulnerability enrichment count (number of unique CVEs/CNVDs enriched via CISA KEV / EPSS / OpenCVE / NVD / CNVD)
   - Filter match counts (Hong Kong direct, Australia direct, Transportation direct, Adjacent)
3. **Email Formatting Note (Compact Standardized Executive HTML Template — Under 95 KB):** Always render the 760px HTML email using `python3 scripts/render_digest_email.py --input <scratch_path>/digest.json --out <scratch_path>/digest_email.html --strict-size` (keeping total HTML size **under 95 KB** so Gmail never clips the message at its 102 KB limit): solid `#0f243e` navy header banner with `4px solid #c8102e` crimson bottom border and inline `SANS ISC INFOCON` badge; 5 white color-bordered KPI cards separated by `2%` spacers; a 3-bullet **Executive Takeaways & Priority Actions** callout box; **7 numbered sections** with color-coded `2px` bottom borders (`1. Filtered Focus — Hong Kong` `#c8102e`/`#fff8f8`, `2. Filtered Focus — Australia` `#1d4ed8`/`#f0f6ff`, `3. Filtered Focus — Transportation Industry` `#d97706`/`#fffbeb` with dashed Direct/Adjacent divider, `4. Vulnerability Enrichment` `#7c3aed` including **EPSS** and **CNVD** columns, highlighting zero-day / actively exploited vulnerabilities with a `ZERO-DAY` badge `#dc2626`, plus an **Active Zero-Days / Unassigned CVEs** callout box, `5. Ransomware Victims & Leak-Site Activity` `#991b1b`/`#fef2f2` consolidating ransomware incidents and leak-site victim claims from RansomLook, Ransomware.live incl. `map/HKG` & `map/AUS`, and other sources, `6. Global Consolidated Digest` `#0f243e` with A/B/C/D color-coded subheadings in compact rows, and `7. Intelligence Statistics by Source` listing **all 60 sources individually** under `#e2e8f0` category subheaders with `Source | Raw | Excl. | Merged | Unique (Excl.)` columns, a distinct red **`Blocked`** pill for WAF/bot-blocked sources instead of plain `0`, and `#0f243e` grand total row); and a `#f1f5f9` footer featuring a clickable link to the **Interactive Web Dashboard** (`https://cyberdigestdaily.com/`). **Strict 1-to-1 Count Rule:** Every KPI card and section header count (Hong Kong, Australia, Transportation Direct/Adjacent, CVEs/KEVs) MUST match the exact 1-to-1 number of individual items displayed in that section in both the HTML email and `web/src/data/digests.js` (`scripts/render_digest_email.py` derives all counts automatically from the arrays).

### 8. Send the Digest via Gmail

1. Follow the `gmail` skill guidelines (use bare `gmail` CLI with `--html --body-file` for full Gmail/Outlook compatibility).
2. Render the formatted UTF-8 HTML digest to the conversation scratch directory (e.g., `scratch/digest_email.html`) via `scripts/render_digest_email.py` in this order (verifying output size is **< 95 KB**):
   - Executive Header Banner (title, collection window, SANS ISC INFOCON badge) & KPI Summary Strip (Unique Items, Hong Kong, Australia, Transportation, New CVEs / KEVs)
   - **Executive Takeaways & Priority Actions** (3 concise action bullets for leadership/SOC)
   - Filtered Focus: Hong Kong, Australia & Transportation Industry (color-coded left-accented sections)
   - Vulnerability Enrichment Table (CVE ID, Product/Vulnerability, CVSS/CWE, EPSS Score & Percentile, CISA KEV status & due date, CNVD, Patch/Action) + **Active Zero-Days / Unassigned CVEs** callout
   - **Ransomware Victims & Leak-Site Activity** (dedicated crimson-accented section consolidating confirmed ransomware incidents and leak-site victim claims from RansomLook, Ransomware.live incl. HK/AU maps, and dark web/news sources)
   - Full Consolidated Digest (categorized compact rows with clickable source links and verification badges)
   - **Intelligence Statistics by Source** (cleanly bordered HTML table at the end of the email covering all 60 sources with distinct `Blocked` badges vs `0`)
   - **Footer with Interactive Web Dashboard Link:** `https://cyberdigestdaily.com/`
3. Send the email to **`<recipient-email>`** with the configured distribution list in **`--bcc`** for the daily 07:00 AM production run (unless the user specifies another recipient or test-only delivery; keep personal email addresses in the scheduled trigger / private `recipients.json` and never commit them to the public repo per `SECURITY.md`):
   - Subject format (avoid `&`, `%`, `"` on Windows): `Daily Cyber and Dark Web Threat Digest (<Date Range>)`
   - Command: `gmail mutate send --to "<recipient-email>" --bcc "<bcc-recipients>" --subject "Daily Cyber and Dark Web Threat Digest (<Date Range>)" --html --body-file "<scratch_path>/digest_email.html"` (omit `--bcc` for single-recipient test runs)
   - If the command is gated by policy, request the `gmail.send({"id":"*"})` permission via `ask_custom_permission` and retry.
   - If running in unattended mode (`AGY_UNATTENDED` is set and `mutate send` is blocked), fall back to `gmail mutate create-draft` with the same `--to`, `--bcc`, `--subject`, and `--html --body-file` flags, and report the draft ID.

### 9. Update Dashboard Data & Save to GitHub (Auto-Deploy GitHub Pages)

After each **4-hourly rolling run** (updating/prepending the `<upcoming_YYYY-MM-DD>-live` entry) and after sending the **daily 07:00 AM HTML digest email** (replacing `<today>-live` with the final enriched `<today>` edition and setting its `label` to `<Month Day1–Day2, Year> (Final)` — or `<Month1 Day1, Year1 – Month2 Day2, Year2> (Final)` across month/year boundaries):
1. Update `<local-repo-path>\web\src\data\digests.js` by prepending the newly merged daily digest archive (keeping previous daily editions in the archive list) and sync `SKILL.md` into `<local-repo-path>\SKILL.md` if modified.
2. Verify the web app still builds cleanly (`npm.cmd run build --prefix "<local-repo-path>\web"`).
3. Stage and commit the updated files in `<local-repo-path>` on branch `main`, and push to `https://github.com/ericywwong/darkweb-x-threat-digest.git` (`git push origin main`), which automatically triggers `.github/workflows/deploy-pages.yml` to update `https://cyberdigestdaily.com/`.

## Output & Validation Checklist

- Include a brief **Deduplication Summary** and 3-bullet **Executive Takeaways** at the top, and a complete **Intelligence Statistics by Source** section at the end of the email (covering all 60 sources, with distinct `Blocked` badges vs `0`).
- Every item must include timestamp, source attribution, clickable URL(s), verification status (confirmed vs. unverified claim), and a concise summary; any item mentioning a CVE/CNVD/CVSS/KEV/EPSS indicator must include enriched technical details via `scripts/enrich_cves.py` (CISA KEV / FIRST.org EPSS / NVD) plus CNVD lookup, and any critical unassigned zero-days must appear in the Section 4 Zero-Day callout.
- Verify that `scripts/crawl_feeds.py` + the browser subagents' host-observed origins (plus sanctioned `site:` search fallback for WAF-blocked sources) cover `https://x.com` (all 17 X.com / web-primary accounts), all eighteen HK web sources (`hk01.com`, `hkej.com`, `hkcert.org`, `scmp.com`, `thestandard.com.hk`, `hongkongfp.com`, `hket.com`, `stheadline.com`, `orientaldaily.on.cc`, `news.rthk.hk`, `govcert.gov.hk`, `pcpd.org.hk`, `cyberdefender.hk`, `hkma.gov.hk`, `cybersecurity.hk`, `news.mingpao.com`, `news.now.com`, `unwire.hk`), all seventeen Australian web sources (`cyber.gov.au`, `oaic.gov.au`, `cisc.gov.au`, `scamwatch.gov.au`, `auscert.org.au`, `apra.gov.au`, `cybercx.com.au`, `cyberdaily.au`, `australiancybersecuritymagazine.com.au`, `itnews.com.au`, `abc.net.au`, `theaustralian.com.au`, `dailytelegraph.com.au`, `afr.com`, `smh.com.au`, `innovationaus.com`, `itwire.com`), and all global/regional web sources (`security.com`, `ithome.com.tw`, `isc.sans.edu`, `asia.nikkei.com`, `reuters.com`, `conflictly.app`, `thedarkwebnews.com`, `threatmon.io`, `securityweek.com`, `ransomlook.io`, `ransomware.live`, `ransom-db.com`), and that the 24-hour cutoff was confirmed across all sixty sources before reporting results.
- Verify strict **1-to-1 count parity** and confirm the rendered HTML email is **under 95 KB** (well below Gmail's 102 KB clipping limit).
- Confirm the Gmail message ID (or draft ID if unattended) after delivery.
