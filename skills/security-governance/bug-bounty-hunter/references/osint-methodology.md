---
name: osint-methodology
description: "Plan and run OSINT for authorized red-team reconnaissance and external attack-surface assessments: seed discovery, asset expansion/enrichment, exposure analysis, reporting, asset graphs, identity/API/JS/mobile/cloud surfaces, confidence and severity, detectability-aware probing, CVE/EPSS/KEV prioritization, attribution, crypto tracing, media forensics, chronolocation."
sources: community, public_research
version: 2.3
triggers:
  - external recon
  - bug bounty recon
  - identity fabric
  - API discovery
  - cloud bucket enumeration
  - vulnerability prioritization
  - OSINT methodology
  - threat actor investigation
---

> **Ghi công:** Chép nguyên văn từ Claude-BugHunter của Sachin Sharma (https://github.com/elementalsouls/Claude-BugHunter), commit ghim `49cfc2aa8d`, giấy phép CC BY 4.0. File gốc: `skills/osint-methodology/SKILL.md`. Xem `NOTICE.md` và `LICENSE-CONTENT` ở thư mục gốc của skill `bug-bounty-hunter`.

# OSINT Methodology — External Red-Team Edition

Core only; full upstream text (§ numbers preserved) is in the detail files below. "Companion skill" references (§16 wordlists, §17 secret catalog, §20 interest rubric, §21 mobile ownership, §22 identity endpoints, §29.2 vuln sources, §39 attack-path templates, §40 severity examples) are upstream `offensive-osint` material, split locally across sibling `references/osint-*.md` files.

## House boundaries (override upstream)

Parent `SKILL.md` governs what may be done; this is technique reference.

- **Authorization:** upstream §1's soft scope check ("ask once, proceed on assertion") is **not** the house rule. No engagement record under parent Bước 0 (type, current scope evidence, asset list) means no testing; naming a target is not authorization. Out-of-list assets stay out even if obviously related (subsidiaries, vendors, employees' personal accounts).
- **Sock puppets (§6.1):** upstream practice, not house practice — do not create fake investigation accounts.
- **Breach/stealer data and secret validation (§22, §6.3, §7.5 item 1):** reference only. Bounty authorization does not cover exploiting/validating other people's leaked credentials; the parent skill removed its breach and secret-validator references. Never paste real PII, credentials, tokens, or API keys into cloud LLMs or third-party services.
- **Tool installs:** unpinned installs in upstream text (e.g. `@latest`) are not followed; installs go through the house intake process.
- **Always-on guardrails:** never weaken auth, rate limits, banners, or scope-enforcing controls; no destructive probes (true SYN scans on production, masscan at line rate, fuzzing/brute-force) outside an explicit DEEP/`--aggressive` mode the engagement allows.

## 0. When to use / when not

Use for: external reconnaissance against an authorized target (red team, in-scope bug bounty, ASM — attack surface management); end-to-end attack-surface mapping (subdomains → assets → exposure → attack paths); person/entity/threat-actor investigation; crypto tracing, media geolocation/forensics, chronolocation; reproducible OSINT campaigns; client deliverables.

Not for: exploitation, post-exploitation, lateral movement, AD escalation, malware development; blue-team content; unclear-authorization targets.

## 1. Confidence levels (§2)

Never claim CONFIRMED without explicit corroboration; when in doubt, downgrade.

- **TENTATIVE** — plausible, indirect, unverified: snippet-only dork match, email pattern inferred from a name, subdomain from one passive source, favicon-hash overlap.
- **FIRM** — directly observed, uncorroborated: subdomain resolves, HEAD-confirmed private bucket, CT-log entry, Shodan banner.
- **CONFIRMED** — multiple independent corroborations or direct verification: crt.sh + DNS + live HTTP agree; bucket listable and files retrievable.

**Rule of three:** three independent weak signals, or one strong + one weak, before asserting linkage. Separate capability from intent/sponsorship; correlation ≠ control. Per-asset upgrade paths: confidence/assets/severity detail file (§2.1).

## 2. Finding format and source hygiene (§3–§4)

Each finding: `id` (stable hash/UUID), `module`, typed `asset_key` (e.g. `sub:api.example.com`), `category` (`SECRET_LEAK`, `OPEN_GRAPHQL_API`, `SSO_EXPOSURE`), `severity` (info|low|medium|high|critical), `confidence`, one-line `title`, 2–5 sentence `description`, `evidence` (url, UTC timestamp, sha256, raw ≤2 KiB), `references` (CVE/advisory/vendor doc), `remediation`.

Every artifact: **URL + UTC timestamp + SHA-256 + tool version + run_id**; always UTC. PNG screenshots; JSONL log, one line per event with `run_id`, for replayability; evidence read-only, separate from working copies. Prefer durable citations (CVE, advisory, ATT&CK, RFC); archive ephemeral sources (archive.today, Wayback SavePageNow) before citing.

Hard rules (§5): vendor labels (TRM, Chainalysis, Arkham) are hypotheses; bridges/mixers mint and burn (no 1:1 flows); one signal never proves ownership; any authorized credential validation is read-only; use local models for sensitive analysis; back off from active defenses (§6.4).

## 3. OpSec and detectability (§6)

Passive by default. Tag every operation's detectability and report tags run, so the client knows what detection should have caught:

- **Low:** Shodan InternetDB, CT logs, Wayback CDX, passive DNS, email enrichment, bucket HEAD, OIDC metadata, `getuserrealm.srf`. **Medium:** user-enumeration endpoints, credential validators (log provider-side), screenshots, Swagger/GraphQL wordlist probes, favicon/JARM. **High:** port scans, full Nuclei on production, subdomain brute-force at scale, SMTP `RCPT TO` enumeration, fuzzing, deep user enumeration past cap.

Active probes only when authorized, in agreed windows, with log volume understood. Detection signs, rising severity: 429/rate-limit headers, captchas, branded WAF pages, status drift (200/401 → 403 from your IP only), banner/timing change, DNS NXDOMAIN, honeypot bait (too-clean `/admin/db_dump.sql`, non-validating `.env`), direct contact. Back off: slow down (halve concurrency, 2–10s jitter) → switch endpoints → switch persona/UA/TLS fingerprint → switch IP → pause 1–24h → document and consult the lead. At WAF block, status drift, or direct contact, stop active probing; never evade an explicit block-list by rotating IPs or reuse a persona from a prior engagement on the same target. Full §6: OpSec detail file.

## 4. Recon pipeline (§7)

Five sequential stages; modules within a stage run concurrently.

1. **Seed discovery** — WHOIS, ASN enumeration, DNS records (A/AAAA/MX/TXT/NS/SOA/CAA), CT history for the root domain.
2. **Asset expansion** — passive subdomains first (crt.sh, VirusTotal, OTX, Shodan), then permutations/bruteforce; buckets; typosquats (dnstwist → resolve → WHOIS); Wayback endpoints; mobile apps; DNS deep walking (NSEC, AXFR); LinkedIn employees → email patterns.
3. **Enrichment** — ports/services (InternetDB before active scans), TLS/JARM/favicon, web tech, WAF/CDN, origin, headers, screenshots, email harvest + SPF/DMARC/DKIM/BIMI/MTA-STS, GitHub dorking, JS analysis, SSO/IdP, API discovery, secrets beyond GitHub (Postman, Stack Exchange, Trello/Notion/Atlassian), vendor/container/CI-CD fingerprinting, job-posting tech inference.
4. **Exposure analysis** — Nuclei, TLS deep audit, misconfiguration probes (`.git/config`, `.env`, `phpinfo.php`, `/actuator/env`, `/actuator/heapdump`, `_cat/indices`, `/console`, `/manager/html`), CVE prioritization (§28). (Upstream breach correlation here is house-barred, above.)
5. **Reporting** — risk scoring, asset-graph export (D3 nodes/links, GraphML, JSON), client report, reproduction package, bounty submission if applicable.

Priority when budget is tight (§7.5, breach item removed): GitHub recon, Nuclei misconfigs, buckets, ports (VPN/RDP/Jenkins/GitLab-CE/Elasticsearch pivot best), email OSINT, web tech/WAF/screenshots, Wayback, DNS deep + email security, certificates, ASN/reverse DNS, WHOIS, typosquats, headers. Budgets, five profiles (1-hour rapid, 4-hour phish-readiness, 1-day, 1-week deep, weekly diff), abort conditions: pipeline detail file (§7.6). Abort on wrong scope (Stage 1), sub-threshold surface (Stage 2), or detection signs.

Modes (§10): investigative (slow, court-grade custody, narrative timeline) vs offensive recon (parallel but rate-limited, written ROE, per-asset findings) — switch posture explicitly. Small orgs (<100) reward deep per-account work; very large orgs reward breadth, automation, scope pruning. Detail: pipeline file (§10–§10.1).

## 5. Asset graph and severity (§8–§9)

Every discovery is a typed asset, never a free-floating string: 29 types across DNS/network, service, identity, code/config, cloud/storage, web, mobile, phishing, collaboration/SaaS. Each carries `type`, typed `key` (dedup by key, not value — `sub:api.example.com` ≠ `webapp:https://api.example.com/`), `value`, deduplicated `sources[]` (provenance non-negotiable), `confidence`, UTC `first_seen`/`last_seen`, and `attrs{}`. Relationships are typed edges (`RESOLVES_TO`, `HOSTED_ON`, `EXPOSES`, `CONTAINS_SECRET`, …). Modules coordinate by JSON sidecars (`mobile_endpoints.json`, `secrets_sidecar.json`), not blocking (§24.2).

Triage by what an asset enables: auth, admin, dev/staging (lower defenses, often prod data), API, customer-facing, marketing last; corporate-ASN IPs before cloud, CDN last; exec/IT/helpdesk/security emails before generic accounts; recent repos and `prod`/`internal`/`secret`-named repos first. Full tables: same detail file (§8).

Severity (§9): **CRITICAL** pre-auth RCE, confirmed credentials, listable production data (`.git/config`, `.env`, unauthenticated `/actuator/env`, open Firebase/Elasticsearch/Docker/Redis/Kubernetes/etcd, `android:debuggable=true`). **HIGH** clear escalation path (repo secret, sourcemap, open GraphQL introspection, subdomain takeover, reflected CORS with credentials, DMARC `p=none`, KEV vendor version). **MEDIUM** disclosure/hardening gaps (missing HSTS/CSP, staging `phpinfo()`, internal hostnames in JS, cleartext, no rate limits). **LOW** marginal (`X-Frame-Options`, `.DS_Store`, test keys, no pinning). **INFO** record only (`security.txt`, private bucket, no DNSSEC). Escalate: HSTS missing on auth paths or wildcard CORS with credentials → HIGH; API interest ≥70 → at least HIGH; KEV match → CRITICAL. Full lists: same file; worked examples in sibling `osint-severity-matrix.md`.

## 6. Attack surfaces (§11–§15)

- **Identity fabric (§11):** `auth/login/sso/idp/iam/identity/accounts/oauth` prefixes + `/.well-known/openid-configuration` on alive hosts. Entra tenant GUID from OIDC `issuer`; `getuserrealm.srf` Managed/Federated/Unknown; Okta `<slug>.okta.com`; ADFS `/adfs/idpinitiatedsignon.aspx`; Google via MX/discovery; SAML metadata; AWS account ID from ARN regex. M365: Teams federation/open external chat, SharePoint/OneDrive subdomains, OAuth `client_id` leaks, `device_authorization_endpoint` (MEDIUM), broad-scope public-client apps (HIGH). User-enumeration deep-mode only, cap 20/tenant. Each IdP = `Service` asset (product, tenant ID, endpoint).
- **API/auth-map (§12):** Swagger/OpenAPI (28 paths), GraphQL (13 paths, introspection, field-suggestion fallback), Postman public search, JS/mobile endpoints — one classifier for auth posture, rate limits, CORS, schema leaks, verb tampering, 0–100 interest score; ≥70 is HIGH/CRITICAL with an attack-path hint.
- **JavaScript (§13):** scrape alive webapps' bundles; sourcemaps are HIGH disclosure — secret-scan `sourcesContent[]`; extract endpoints and internal-host leakage (RFC1918, internal suffixes, K8s DNS = MEDIUM); Next.js manifests enumerate routes. Budgets: 40 webapps (120 deep), 40 JS files/webapp (80 deep), 2 MiB/file, 10s timeout.
- **Mobile (§14):** google-play-scraper + iTunes Search; deep-analyze only at ownership confidence ≥70; APK analysis (manifest, resources, dex strings) feeds secret scanning and backend hostnames via sidecar. Manifest: debuggable CRITICAL; sensitive deep-link/JS-bridge WebView HIGH; allowBackup/cleartext/unprotected exported MEDIUM; no pinning LOW. `https://{project}.firebaseio.com/.json` returning data is CRITICAL. iOS discovery-only; do not auto-download.
- **Cloud (§15):** permute bucket names from domain/stems/brand (generic stems only with target tokens); HEAD first (200/301 exists, 403 private, 404 skip); listable CRITICAL, URL-readable HIGH, private INFO; extract account/project/tenant IDs from errors.

Full §11–§15 text: attack-surfaces detail file. Concrete endpoints and wordlists: siblings `osint-identity-fabric.md`, `osint-probes-and-wordlists.md`.

## 7. Specialized investigations (§16–§21, §23, §25)

- **Crypto (§16):** track flows/clusters; start L2 from L1 bridge events; mind mint/burn, MEV false trails, 7-day optimistic-rollup window; profile wallets/exchanges/NFTs by age, activity, connections, balance history.
- **Image/video (§17–§18):** reverse search (Lens; Yandex for RU/East-European), EXIF, forensics (ELA, clone/noise, Content Credentials), geolocation (foreground/background, Street View, Overpass Turbo); video context, Bluesky DID/plc and Mastodon WebFinger specifics, auditory clues, frame extraction; prefer originals over re-encodes.
- **Chronolocation (§19):** shadows (SunCalc, ShadeMap), astronomy (Stellarium, MoonCalc), historical satellite imagery; WKT coordinates, hashed tiles.
- **Threat actors (§20):** scope a hypothesis, harvest/validate IOCs, map infrastructure (CT SANs/issuers/serials, NS reuse, registrar accounts, HTML fingerprints), profile artifacts (PDB paths, Rich headers, SSDEEP/TLSH, YARA), falsify alternatives, map TTPs to ATT&CK; prefer durable pivots over IPs. Russia: EGRUL/Rusprofile/zakupki/hh.ru, `whois.tcinet.ru`, VK/Telegram, search in Russian. China: gsxt/Tianyancha/Qichacha, ICP→USCC, CNNIC WHOIS, Weibo/WeChat/Zhihu/Bilibili, Chinese + Pinyin.
- **People/infrastructure/synthetic media (§21, §23, §25):** username enumeration (WhatsMyName, Sherlock, Maigret), social graphs; Shodan/Censys/Onyphe/DNSDB, crt.sh/SecurityTrails, malware triage → sandbox → STIX 2.1, Telegram/WeChat preservation (IDs, UTC, hashes; expect link rot); synthetic-media checks (Sensity, Hive, Reality Defender, Content Credentials). Face search only within compliance limits.

Verify tool lists (upstream snapshot). Full text: specialized-investigations detail file; siblings `osint-specialized-osint.md`, `osint-people-osint.md`.

## 8. Exposure, automation, origin, prioritization (§22, §24, §26–§28)

Breach × identity (§22) is upstream's highest-ROI technique and **reference only here**. Its severity shape still informs reporting: ≥10 employees compromised CRITICAL, 1–9 HIGH, end-users MEDIUM, domain-only INFO; stealer logs are PII (encrypted, hashed, redacted).

Automation (§24): sidecar JSON drops, asset-graph upserts, or late-binding queues; multi-engine dork runs need per-engine rate limits, classification, URL dedup, snippet-only = TENTATIVE, persistent corpus DB. Evidence: per-engagement SQLite, JSONL run log, SHA-256, PNG screenshots, ≤2 KiB raw HTTP, reproduction package.

Anti-patterns (§26, full list in detail file): single-source attribution, vendor labels as truth, favicon = ownership, 1:1 bridge flows, snippet dorks as confirmed, PII into cloud LLMs, mirror-imaging, IP-geolocation attribution, CT-lag/Wayback-gap blindness, trusting `whoami`, untyped assets, skipping scope/UTC, probing past WAF blocks.

Origin discovery behind a CDN (§27): DNS-history pivot (pre-CDN IPs outside CDN ranges), certificate SAN pivot, favicon-mm3/JARM clustering, direct-IP probe with `Host` header, auxiliary subdomains skipping the CDN (`mail/ftp/cpanel/direct/origin/dev/staging`), error-page/header leakage, email-bounce `Received:` headers. History-only TENTATIVE, Host-probe match FIRM, probe + SAN + favicon CONFIRMED — never claim origin on one signal.

Vulnerability prioritization (§28): KEV +50, EPSS ≥0.7 +30 (0.3–0.69 +15), Metasploit +25, public POC +15, unauthenticated +20, network vector +15, CVSS ≥9.0 +15, advisory +10. Tiers: ≥100 P0, 70–99 P1, 40–69 P2, <40 P3. Validation is one read-only proof, never the exploit, unless ROE permits. CVE-less findings score on their own interest — do not gate on CVE availability.

Full §22/§24/§27/§28 text: exposure/automation/origin detail file; §26 in the confidence/assets/severity file.

## 9. Phishing feasibility and reporting (§29–§31)

Authorized engagements only; payload crafting is out of scope. Three lists: registered typosquats (findings), available typosquats (shortlist), cert-SAN impersonation patterns (stem + `secure/login/vpn/portal/helpdesk/verify/…`). Takeover-able subdomains need lead sign-off before going live. Spoofing: SPF softfail/absent + DMARC `p=none` HIGH; `-all` + `p=reject` very low. Pretexts use reporting lines, corporate events, vendor relationships, conferences, GitHub work, locations. Infrastructure: prior approval, full logging, isolation, prompt teardown.

Bug-bounty reports (§30): title `[Severity] [component] description`, summary, numbered copy-pasteable reproduction, sanitized PoC, quantified impact, severity per program (HackerOne CVSS, Bugcrowd VRT P1–P5, Intigriti tiers — never inflate), concrete remediation. Unprogrammed targets: `/.well-known/security.txt`, then `security@`/`abuse@`, WHOIS abuse contact, CERT/CC, 90-day disclosure. Never include others' PII, publish early, escalate on social media first, demand a bounty, or duplicate across programs.

Client deliverables (§31), planned from the start: exec summary (top 3–5 findings, business language, posture, metrics incl. detectability, 7/30-day steps), per-finding cards, CVSS→business translation, cadence (Day-1 EOD, first-CRITICAL/50% check-in, same-day preliminary, final, re-test), reproduction package as source of truth. Templates: phishing-and-reporting detail file.

Self-test, changelog, full triggers, upstream chains: triggers/self-test detail file.

## Detail Files

Open with `muse.read` as needed; each preserves § numbers and attribution.

- `được lưu kèm trong thư viện cá nhân — §2.1 upgrade table, §8 asset graph/triage, §9 severity, §26 anti-patterns. Open when grading confidence/severity or triaging assets.
- `được lưu kèm trong thư viện cá nhân — §6.1–§6.4 (sock puppets and validators non-house; detectability tags, back-off). Open when probes draw limits/captchas/WAF.
- `được lưu kèm trong thư viện cá nhân — §7 checklists/priority/budgets/profiles, §10 modes/scale. Open when scoping or budgeting.
- `được lưu kèm trong thư viện cá nhân — §11 identity/M365, §12 API, §13 JS, §14 mobile/Firebase, §15 buckets. Open when mapping a surface.
- `được lưu kèm trong thư viện cá nhân — §16 crypto, §17–§19 media/chronolocation, §20 threat actors, §21 people, §23 infrastructure, §25 synthetic media. Open for investigative work.
- `được lưu kèm trong thư viện cá nhân — §22 breach (reference only), §24 automation/evidence, §27 origin, §28 CVE rubric. Open for origin work or CVE triage.
- `được lưu kèm trong thư viện cá nhân — §29 phishing feasibility, §30 disclosure, §31 client templates. Open when writing a submission or deliverable.
- `được lưu kèm trong thư viện cá nhân — full trigger list, §32 self-test, §33 changelog, related-skill chains. Open to verify behavior or provenance.
