import React, { useEffect, useMemo, useState } from 'react';
import {
  ShieldAlert,
  Globe,
  Train,
  Bug,
  BarChart3,
  Search,
  ExternalLink,
  Sun,
  Moon,
  CheckCircle2,
  AlertTriangle,
  Radio,
} from 'lucide-react';
import { DIGEST_ARCHIVES } from './data/digests.js';

function getStatusClass(status) {
  switch (status) {
    case 'CONFIRMED':
      return 'pill-red';
    case 'UNVERIFIED':
      return 'pill-slate';
    case 'PRECAUTIONARY':
    case 'ADVISORY':
    case 'RESEARCH':
      return 'pill-blue';
    default:
      return 'pill-amber';
  }
}

function getSourceStatusClass(status) {
  const s = String(status || '').toLowerCase();
  if (s.includes('block') || s.includes('error') || s.includes('403') || s.includes('401') || s.includes('567')) {
    return 'pill-red';
  }
  if (s.includes('partial') || s.includes('paywall') || s.includes('cap') || s.includes('gate') || s.includes('holiday')) {
    return 'pill-amber';
  }
  return 'pill-green';
}

function isHkIncident(item) {
  return (item.regions || []).includes('Hong Kong');
}

function isAuIncident(item) {
  return (item.regions || []).includes('Australia');
}

function isTransportIncident(item) {
  return (item.sectors || []).some((s) => {
    const low = s.toLowerCase();
    return (
      low.includes('transport') ||
      low.includes('aviation') ||
      low.includes('rail') ||
      low.includes('logistics') ||
      low.includes('maritime')
    );
  });
}

function isZeroDayIncident(item) {
  if (item.isZeroDay) return true;
  return /zero-day|0-day|exploited in the wild|exploited in wild/i.test(
    `${item.title || ''} ${item.summary || ''}`
  );
}

function isZeroDayCve(c) {
  if (c.isZeroDay) return true;
  return /zero-day|0-day|exploited in wild|exploited in the wild|eu kev/i.test(
    `${c.exploitStatus || ''} ${c.action || ''} ${c.flaw || ''}`
  );
}

const RANSOMWARE_RE = /\bransomware\b|\bransomlook\b|ransomware\.live|\bransom-db\b|\bextortion\b|\blockbit\b|\bqilin\b|\bakira\b|\bclop\b|\bblackcat\b|\balphv\b|\brhysida\b|\binc\s+ransom\b|\bdragonforce\b|\bsafepay\b|\bsinobi\b|\b(?:play|fog|wasp|n0n|medusa|lynx|emperador|mimori|syntax)\s+(?:ransomware|gang|group|leak|published|claimed|extortion)\b|\(group:\s*[^)]+\)|\bby\s+(?:n0n|wasp|emperador|mimori|play|fog)\b/i;

function isRansomwareIncident(item) {
  if (item.isRansomware || String(item.category || '').toLowerCase().includes('ransomware')) return true;
  const hay = `${item.title || ''} ${item.summary || ''} ${(item.sources || []).map((s) => s.name).join(' ')}`;
  return RANSOMWARE_RE.test(hay);
}

function getCardAccent(item) {
  if (isHkIncident(item)) return 'accent-hk';
  if (isTransportIncident(item)) return 'accent-tr';
  if (isAuIncident(item)) return 'accent-au';
  if (item.category === 'Vulnerability & Malware') return 'accent-vuln';
  return '';
}

function formatArchiveLabel(archive) {
  const raw = String(archive?.label || '');
  if (String(archive?.id || '').endsWith('-live')) return raw;
  return `${raw.replace(/\s*\(Final(?:\s+\d{4})?\)\s*$/i, '').trim()} (Final)`;
}

export default function App() {
  const [archives, setArchives] = useState(DIGEST_ARCHIVES);
  const [selectedArchiveId, setSelectedArchiveId] = useState(DIGEST_ARCHIVES[0].id);
  const [activeTab, setActiveTab] = useState('incidents'); // incidents | cves | sources
  const [regionFilter, setRegionFilter] = useState('ALL');
  const [statusFilter, setStatusFilter] = useState('ALL');
  const [sourceGroupFilter, setSourceGroupFilter] = useState('ALL');
  const [query, setQuery] = useState('');
  const [theme, setTheme] = useState('dark');

  useEffect(() => {
    document.documentElement.setAttribute('data-theme', theme);
  }, [theme]);

  const digest = useMemo(
    () => archives.find((a) => a.id === selectedArchiveId) || archives[0],
    [archives, selectedArchiveId]
  );

  const liveCounts = useMemo(() => {
    const incidents = digest.incidents || [];
    const cves = digest.cves || [];
    return {
      incidents: incidents.length,
      hk: incidents.filter(isHkIncident).length,
      au: incidents.filter(isAuIncident).length,
      transport: incidents.filter(isTransportIncident).length,
      cves: cves.length,
      inKev: cves.filter((c) => c.inKev).length,
    };
  }, [digest]);

  const filteredIncidents = useMemo(() => {
    const q = query.trim().toLowerCase();
    return (digest.incidents || []).filter((item) => {
      if (regionFilter === 'HK' && !isHkIncident(item)) return false;
      if (regionFilter === 'AU' && !isAuIncident(item)) return false;
      if (regionFilter === 'TRANSPORT' && !isTransportIncident(item)) return false;
      if (statusFilter === 'CONFIRMED' && item.status !== 'CONFIRMED') return false;
      if (statusFilter === 'UNVERIFIED' && item.status !== 'UNVERIFIED') return false;
      if (statusFilter === 'ZERO_DAY' && !isZeroDayIncident(item)) return false;
      if (q) {
        const hay = `${item.title} ${item.summary} ${(item.regions || []).join(' ')} ${(item.sectors || []).join(' ')} ${(item.cves || []).join(' ')} ${(item.sources || []).map((s) => s.name).join(' ')}`.toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });
  }, [digest, regionFilter, statusFilter, query]);

  const zeroDayCves = useMemo(
    () => (digest.cves || []).filter(isZeroDayCve),
    [digest]
  );

  const filteredRansomware = useMemo(() => {
    const q = query.trim().toLowerCase();
    const base = Array.isArray(digest.ransomware)
      ? digest.ransomware
      : (digest.incidents || []).filter(isRansomwareIncident);
    return base.filter((item) => {
      if (!q) return true;
      const hay = `${item.title} ${item.summary} ${(item.regions || []).join(' ')} ${(item.sectors || []).join(' ')} ${(item.cves || []).join(' ')} ${(item.sources || []).map((s) => s.name).join(' ')}`.toLowerCase();
      return hay.includes(q);
    });
  }, [digest, query]);

  const filteredCves = useMemo(() => {
    const q = query.trim().toLowerCase();
    return (digest.cves || []).filter((c) => {
      if (!q) return true;
      return `${c.cve} ${c.cnvd || ''} ${c.product} ${c.flaw} ${c.cwe || ''} ${c.action}`.toLowerCase().includes(q);
    });
  }, [digest, query]);

  const groupedSources = useMemo(() => {
    const q = query.trim().toLowerCase();
    const list = (digest.sourceStats || []).filter((s) => {
      if (sourceGroupFilter !== 'ALL' && s.group !== sourceGroupFilter) return false;
      if (q && !`${s.name} ${s.group} ${s.status}`.toLowerCase().includes(q)) return false;
      return true;
    });
    const groups = new Map();
    for (const s of list) {
      if (!groups.has(s.group)) groups.set(s.group, []);
      groups.get(s.group).push(s);
    }
    return Array.from(groups.entries());
  }, [digest, sourceGroupFilter, query]);

  return (
    <div className="app-shell" data-theme={theme}>
      {/* Top Executive Header */}
      <header className="top-banner">
        <div className="top-banner-inner">
          <div>
            <div className="kicker">
              <Radio size={14} />
              <span>CYBER THREAT INTELLIGENCE DASHBOARD &bull; {digest.edition}</span>
            </div>
            <h1 className="brand-title">Daily Cyber &amp; Dark Web Threat Digest</h1>
            <div className="brand-sub">
              <span><strong>Window:</strong> {digest.window}</span>
              <span>|</span>
              <span>
                <strong>SANS ISC INFOCON:</strong>{' '}
                <span className="status-pill pill-green">{digest.sansInfocon}</span>
              </span>
            </div>
          </div>

          <div className="header-controls">
            <select
              className="archive-select"
              value={selectedArchiveId}
              onChange={(e) => {
                setSelectedArchiveId(e.target.value);
                setRegionFilter('ALL');
                setStatusFilter('ALL');
              }}
              aria-label="Select Digest Archive"
            >
              {archives.map((a) => (
                <option key={a.id} value={a.id}>
                  {formatArchiveLabel(a)}
                </option>
              ))}
            </select>

            <button
              className="btn"
              onClick={() => setTheme((t) => (t === 'dark' ? 'light' : 'dark'))}
              title="Toggle Light / Dark Mode"
            >
              {theme === 'dark' ? <Sun size={15} /> : <Moon size={15} />}
              {theme === 'dark' ? 'Light' : 'Dark'}
            </button>
          </div>
        </div>
      </header>

      <main className="main-content">
        {/* KPI Cards (computed live from the exact filter predicates for 1-to-1 parity) */}
        <section className="kpi-grid">
          <div
            className="kpi-card kpi-navy"
            onClick={() => {
              setActiveTab('incidents');
              setRegionFilter('ALL');
              setStatusFilter('ALL');
              setQuery('');
            }}
          >
            <div className="kpi-head">
              <span>Displayed Incidents</span>
              <ShieldAlert size={15} />
            </div>
            <div className="kpi-value">{liveCounts.incidents}</div>
            <div className="kpi-meta">
              {digest.totals.raw} Raw &rarr; {digest.totals.unique} Unique
            </div>
          </div>

          <div
            className="kpi-card kpi-hk"
            onClick={() => {
              setActiveTab('incidents');
              setRegionFilter('HK');
              setStatusFilter('ALL');
              setQuery('');
            }}
          >
            <div className="kpi-head">
              <span>Hong Kong</span>
              <Globe size={15} />
            </div>
            <div className="kpi-value" style={{ color: '#ef4444' }}>{liveCounts.hk}</div>
            <div className="kpi-meta">Direct Matches</div>
          </div>

          <div
            className="kpi-card kpi-au"
            onClick={() => {
              setActiveTab('incidents');
              setRegionFilter('AU');
              setStatusFilter('ALL');
              setQuery('');
            }}
          >
            <div className="kpi-head">
              <span>Australia</span>
              <Globe size={15} />
            </div>
            <div className="kpi-value" style={{ color: '#3b82f6' }}>{liveCounts.au}</div>
            <div className="kpi-meta">Direct Matches</div>
          </div>

          <div
            className="kpi-card kpi-tr"
            onClick={() => {
              setActiveTab('incidents');
              setRegionFilter('TRANSPORT');
              setStatusFilter('ALL');
              setQuery('');
            }}
          >
            <div className="kpi-head">
              <span>Transportation</span>
              <Train size={15} />
            </div>
            <div className="kpi-value" style={{ color: '#f59e0b' }}>{liveCounts.transport}</div>
            <div className="kpi-meta">Rail, Maritime &amp; Logistics</div>
          </div>

          <div
            className="kpi-card kpi-cve"
            onClick={() => {
              setActiveTab('cves');
              setQuery('');
            }}
          >
            <div className="kpi-head">
              <span>CVEs / Advisories</span>
              <Bug size={15} />
            </div>
            <div className="kpi-value" style={{ color: '#a855f7' }}>{liveCounts.cves}</div>
            <div className="kpi-meta">{liveCounts.inKev} in CISA KEV</div>
          </div>
        </section>

        <div className="enrichment-strip">
          <CheckCircle2 size={16} color="#22c55e" />
          <span>
            <strong>Enrichment &amp; Coverage:</strong> {digest.enrichmentSummary}
          </span>
        </div>

        {digest.executiveTakeaways && digest.executiveTakeaways.length > 0 && (
          <section className="takeaways-box">
            <div className="takeaways-head">Executive Takeaways &amp; Priority Actions</div>
            <ul className="takeaways-list">
              {digest.executiveTakeaways.map((t, idx) => (
                <li key={idx}>
                  <strong>{t.label}:</strong> {t.text}
                </li>
              ))}
            </ul>
          </section>
        )}

        {/* Navigation Toolbar */}
        <div className="toolbar">
          <div className="nav-tabs">
            <button
              className={`nav-tab ${activeTab === 'incidents' ? 'active' : ''}`}
              onClick={() => setActiveTab('incidents')}
            >
              <ShieldAlert size={15} />
              Incidents ({filteredIncidents.length})
            </button>
            <button
              className={`nav-tab ${activeTab === 'cves' ? 'active' : ''}`}
              onClick={() => setActiveTab('cves')}
            >
              <Bug size={15} />
              CVE / EPSS / KEV ({filteredCves.length})
            </button>
            <button
              className={`nav-tab ${activeTab === 'ransomware' ? 'active' : ''}`}
              onClick={() => setActiveTab('ransomware')}
            >
              <AlertTriangle size={15} />
              Ransomware Victims ({filteredRansomware.length})
            </button>
            <button
              className={`nav-tab ${activeTab === 'sources' ? 'active' : ''}`}
              onClick={() => setActiveTab('sources')}
            >
              <BarChart3 size={15} />
              Cyber Intelligence Stat by Source ({digest.sourceStats.length} sources)
            </button>
          </div>

          <div className="search-box">
            <Search size={15} color="var(--text-dim)" />
            <input
              type="text"
              placeholder="Search incidents, CVEs, organizations, sources..."
              value={query}
              onChange={(e) => setQuery(e.target.value)}
            />
          </div>
        </div>

        {/* TAB 1: INCIDENTS */}
        {activeTab === 'incidents' && (
          <>
            <div className="filter-pills">
              {[
                ['ALL', 'All Regions'],
                ['HK', 'Hong Kong'],
                ['AU', 'Australia'],
                ['TRANSPORT', 'Transportation / Rail / Logistics'],
              ].map(([val, label]) => (
                <button
                  key={val}
                  className={`filter-pill ${regionFilter === val ? 'active' : ''}`}
                  onClick={() => setRegionFilter(val)}
                >
                  {label}
                </button>
              ))}
              <span style={{ width: 1, background: 'var(--border)', margin: '0 4px' }} />
              {[
                ['ALL', 'All Statuses'],
                ['CONFIRMED', 'Confirmed Only'],
                ['UNVERIFIED', 'Unverified Claims'],
                ['ZERO_DAY', 'Zero-Day Only'],
              ].map(([val, label]) => (
                <button
                  key={val}
                  className={`filter-pill ${statusFilter === val ? 'active' : ''}`}
                  onClick={() => setStatusFilter(val)}
                >
                  {label}
                </button>
              ))}
            </div>

            <div className="incident-grid">
              {filteredIncidents.map((item) => {
                const zeroDay = isZeroDayIncident(item);
                const ransom = isRansomwareIncident(item);
                return (
                <article key={item.id} className={`incident-card ${getCardAccent(item)} ${zeroDay ? 'is-zeroday' : ''}`}>
                  <div className="incident-top">
                    <h3 className="incident-title">{item.title}</h3>
                    <span className="incident-time mono">{item.timestamp}</span>
                  </div>

                  <div className="tag-row">
                    <span className={`status-pill ${getStatusClass(item.status)}`}>{item.status}</span>
                    {zeroDay && <span className="status-pill pill-zeroday">ZERO-DAY</span>}
                    {ransom && <span className="status-pill pill-ransomware">RANSOMWARE</span>}
                    {item.regions.map((r) => (
                      <span key={r} className="tag">{r}</span>
                    ))}
                    {item.sectors.map((s) => (
                      <span key={s} className="tag">{s}</span>
                    ))}
                    {item.cves.map((c) => (
                      <span key={c} className="tag tag-cve mono">{c}</span>
                    ))}
                  </div>

                  <p className="incident-summary">{item.summary}</p>

                  {item.sources.length > 0 && (
                    <div className="sources-row">
                      {item.sources.map((src, i) => (
                        <a
                          key={`${src.name}-${i}`}
                          href={src.url}
                          target="_blank"
                          rel="noreferrer"
                          className="source-link"
                        >
                          {src.name}
                          <ExternalLink size={11} />
                        </a>
                      ))}
                    </div>
                  )}
                </article>
                );
              })}
            </div>
          </>
        )}

        {/* TAB 2: CVE / EPSS / KEV / CNVD */}
        {activeTab === 'cves' && (
          <>
            {(zeroDayCves.length > 0 || (digest.unassignedZeroDays && digest.unassignedZeroDays.length > 0)) && (
              <section className="zeroday-box" style={{ marginBottom: 16 }}>
                <div className="zeroday-head">
                  Highlighted Zero-Day &amp; Actively Exploited Vulnerabilities ({zeroDayCves.length + (digest.unassignedZeroDays?.length || 0)})
                </div>
                <ul className="takeaways-list">
                  {zeroDayCves.map((c) => (
                    <li key={`zd-${c.cve}`}>
                      <span className="status-pill pill-zeroday" style={{ marginRight: 6 }}>ZERO-DAY</span>
                      <strong className="mono">{c.cve}</strong> ({c.product} &bull; CVSS {c.cvss ? c.cvss.toFixed(1) : 'N/A'}) &mdash; {c.exploitStatus}. {c.action}
                    </li>
                  ))}
                  {(digest.unassignedZeroDays || []).map((z, idx) => (
                    <li key={`uzd-${idx}`}>
                      <span className="status-pill pill-zeroday" style={{ marginRight: 6 }}>ZERO-DAY</span>
                      <strong>{z.name}</strong> &mdash; {z.summary}
                    </li>
                  ))}
                </ul>
              </section>
            )}

            <div className="table-wrap">
              <table className="data-table">
                <thead>
                  <tr>
                    <th>CVE / CNVD ID</th>
                    <th>Product &amp; Flaw</th>
                    <th>CVSS / CWE</th>
                    <th>EPSS (30d / %ile)</th>
                    <th>CISA KEV &amp; Exploitation</th>
                    <th>Recommended Action</th>
                  </tr>
                </thead>
                <tbody>
                  {filteredCves.map((c) => {
                    const zeroDay = isZeroDayCve(c);
                    return (
                    <tr key={c.cve} className={c.inKev ? 'row-kev' : zeroDay ? 'row-zeroday' : ''}>
                      <td className="mono" style={{ fontWeight: 700, whiteSpace: 'nowrap' }}>
                        <div>{c.cve}</div>
                        {zeroDay && (
                          <div style={{ marginTop: 4 }}>
                            <span className="status-pill pill-zeroday">ZERO-DAY</span>
                          </div>
                        )}
                        {c.cnvd && (
                          <a href={c.cnvdUrl} target="_blank" rel="noreferrer" style={{ fontSize: 11.5 }}>
                            {c.cnvd}
                          </a>
                        )}
                      </td>
                      <td>
                        <strong>{c.product}</strong>
                        <div style={{ color: 'var(--text-muted)', fontSize: 12.5 }}>{c.flaw}</div>
                      </td>
                      <td style={{ whiteSpace: 'nowrap' }}>
                        <strong style={{ color: c.cvss >= 9 ? '#ef4444' : c.cvss >= 7 ? '#f59e0b' : 'var(--text)' }}>
                          {c.cvss ? `${c.cvss.toFixed(1)} ${c.severity}` : c.severity}
                        </strong>
                        <div style={{ fontSize: 11.5, color: 'var(--text-dim)' }}>
                          {c.cvssVersion} &bull; {c.cwe || 'N/A'}
                        </div>
                      </td>
                      <td>
                        {c.epss !== null ? (
                          <>
                            <strong style={{ color: c.epss >= 50 ? '#ef4444' : 'var(--text)' }}>
                              {c.epss.toFixed(2)}%
                            </strong>
                            <div style={{ fontSize: 11, color: 'var(--text-dim)' }}>
                              {c.epssPercentile}th %ile
                            </div>
                            <div className="epss-bar-track">
                              <div
                                className={`epss-bar-fill ${c.epss >= 50 ? 'high' : ''}`}
                                style={{ width: `${Math.max(4, Math.min(100, c.epss))}%` }}
                              />
                            </div>
                          </>
                        ) : (
                          <span style={{ color: 'var(--text-dim)', fontSize: 12 }}>
                            {c.cve && c.cve.startsWith('CVE-') ? 'Pending 07:00' : 'N/A (No CVE)'}
                          </span>
                        )}
                      </td>
                      <td>
                        {c.inKev ? (
                          <>
                            <span className="status-pill pill-red">IN KEV</span>
                            <div style={{ fontSize: 11.5, marginTop: 4 }}>
                              Due: <strong>{c.kevDue}</strong> &bull; Ransomware: <strong>{c.ransomware}</strong>
                            </div>
                          </>
                        ) : (
                          <span className="status-pill pill-amber">{c.exploitStatus}</span>
                        )}
                      </td>
                      <td style={{ fontSize: 12.5, color: 'var(--text-muted)' }}>{c.action}</td>
                    </tr>
                    );
                  })}
                </tbody>
              </table>
            </div>
          </>
        )}

        {/* TAB 3: RANSOMWARE VICTIMS & LEAK-SITE ACTIVITY */}
        {activeTab === 'ransomware' && (
          <>
            {filteredRansomware.length === 0 ? (
              <div className="enrichment-strip">
                <AlertTriangle size={16} color="#ef4444" />
                <span>
                  0 ransomware incidents or leak-site victim claims in this edition.
                </span>
              </div>
            ) : (
              <div className="incident-grid">
                {filteredRansomware.map((item, idx) => (
                  <article key={item.id || `rw-${idx}`} className="incident-card accent-hk">
                    <div className="incident-top">
                      <h3 className="incident-title">{item.title}</h3>
                      <span className="incident-time mono">{item.timestamp}</span>
                    </div>

                    <div className="tag-row">
                      <span className={`status-pill ${getStatusClass(item.status)}`}>{item.status}</span>
                      <span className="status-pill pill-ransomware">RANSOMWARE</span>
                      {(item.regions || []).map((r) => (
                        <span key={r} className="tag">{r}</span>
                      ))}
                      {(item.sectors || []).map((s) => (
                        <span key={s} className="tag">{s}</span>
                      ))}
                      {(item.cves || []).map((c) => (
                        <span key={c} className="tag tag-cve mono">{c}</span>
                      ))}
                    </div>

                    <p className="incident-summary">{item.summary}</p>

                    {(item.sources || []).length > 0 && (
                      <div className="sources-row">
                        {item.sources.map((src, i) => (
                          <a
                            key={`${src.name}-${i}`}
                            href={src.url}
                            target="_blank"
                            rel="noreferrer"
                            className="source-link"
                          >
                            {src.name}
                            <ExternalLink size={11} />
                          </a>
                        ))}
                      </div>
                    )}
                  </article>
                ))}
              </div>
            )}
          </>
        )}

        {/* TAB 4: CYBER INTELLIGENCE STAT BY SOURCE */}
        {activeTab === 'sources' && (
          <>
            {digest.sourceStats.length === 0 ? (
              <div className="enrichment-strip">
                <AlertTriangle size={16} color="#f59e0b" />
                <span>
                  Full source statistics are compiled during the daily 07:00 AM merge. Switch to a complete daily edition to inspect all sources.
                </span>
              </div>
            ) : (
              <>
                <div className="filter-pills">
                  {['ALL', ...Array.from(new Set(digest.sourceStats.map((s) => s.group)))].map(
                    (g) => (
                      <button
                        key={g}
                        className={`filter-pill ${sourceGroupFilter === g ? 'active' : ''}`}
                        onClick={() => setSourceGroupFilter(g)}
                      >
                        {g === 'ALL' ? `All Sources (${digest.sourceStats.length})` : g}
                      </button>
                    )
                  )}
                </div>

                <div className="table-wrap">
                  <table className="data-table">
                    <thead>
                      <tr>
                        <th>Source</th>
                        <th style={{ textAlign: 'center' }}>Raw</th>
                        <th style={{ textAlign: 'center' }}>Excluded</th>
                        <th style={{ textAlign: 'center' }}>Merged</th>
                        <th style={{ textAlign: 'center' }}>Unique (Excl.)</th>
                        <th>Status</th>
                      </tr>
                    </thead>
                    <tbody>
                      {groupedSources.map(([group, rows]) => (
                        <React.Fragment key={group}>
                          <tr className="group-row">
                            <td colSpan={6}>{group}</td>
                          </tr>
                          {rows.map((s) => (
                            <tr key={s.name}>
                              <td>{s.name}</td>
                              <td align="center" className="mono">{s.raw}</td>
                              <td align="center" className="mono">{s.excl}</td>
                              <td align="center" className="mono">{s.merged}</td>
                              <td align="center" className="mono">
                                <strong>{s.unique}</strong> ({s.exclusive})
                              </td>
                              <td>
                                <span className={`status-pill ${getSourceStatusClass(s.status)}`}>{s.status}</span>
                              </td>
                            </tr>
                          ))}
                        </React.Fragment>
                      ))}
                    </tbody>
                  </table>
                </div>
              </>
            )}
          </>
        )}
      </main>

      <footer className="footer">
        <strong>darkweb-x-threat-digest</strong> &bull; Cyber Intelligence Stat by Source ({digest.sourceStats.length} sources) &bull; Unverified dark web claims are explicitly labeled and do not constitute breach confirmation.
      </footer>
    </div>
  );
}
