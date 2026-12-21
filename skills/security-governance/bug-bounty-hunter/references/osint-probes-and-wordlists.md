> **Ghi công:** Thích nghi (tóm tắt, tách file chi tiết, sửa số đếm trong tiêu đề mục) từ Claude-BugHunter của Sachin Sharma (https://github.com/elementalsouls/Claude-BugHunter), commit ghim `49cfc2aa8d`, giấy phép CC BY 4.0. File gốc: `skills/offensive-osint/references/probes-and-wordlists.md`. Xem `NOTICE.md` và `LICENSE-CONTENT` ở thư mục gốc của skill `bug-bounty-hunter`.

# Probes & Wordlists

Reference content for the `offensive-osint` skill, originally §16 of the monolithic SKILL.md. This file is the routing layer: what to probe, what severity a hit carries, and which detail file holds the full wordlist, table, or command. Section numbers (§16.1–§16.24) are preserved in the detail files so cross-references from sibling references still resolve.

## Where each probe set lives

| Task | Sections | Detail file |
|---|---|---|
| API surface: Swagger/OpenAPI, GraphQL | §16.1–16.2 | `osint-probes-api-and-webapp.md` |
| Security headers, always-on HTTP checks | §16.4–16.5 | `osint-probes-api-and-webapp.md` |
| SAML metadata, SSO prefixes, OIDC discovery | §16.6–16.7 | `osint-probes-api-and-webapp.md` |
| JS guess-paths, endpoint regexes, internal-host regexes | §16.9–16.11 | `osint-probes-api-and-webapp.md` |
| High-risk open ports (start from Shodan InternetDB) | §16.3 | `osint-probes-ports-and-platforms.md` |
| Edge/vendor appliances, cloud-native URLs | §16.16–16.17 | `osint-probes-ports-and-platforms.md` |
| Container/Kubernetes and CI/CD exposure | §16.18–16.19 | `osint-probes-ports-and-platforms.md` |
| Cloud-bucket permutations (S3/GCS/Azure) | §16.8 | `osint-probes-cloud-takeover-docs.md` |
| Subdomain-takeover fingerprints | §16.12 | `osint-probes-cloud-takeover-docs.md` |
| Public doc/wiki/board leaks + dorks | §16.20 | `osint-probes-cloud-takeover-docs.md` |
| Runnable curl one-liners, secret validators, evidence saving | §16.13 | `osint-probes-curl-cookbook.md` |
| Email security SPF/DMARC/DKIM/BIMI/MTA-STS/DNSSEC | §16.14 | `osint-probes-email-dns-origin.md` |
| Origin discovery behind a CDN | §16.15 | `osint-probes-email-dns-origin.md` |
| WHOIS/RDAP and the DNS/TXT-token catalog | §16.21–16.22 | `osint-probes-email-dns-origin.md` |
| Wayback CDX, incl. legacy-extension pivot | §16.23 | `osint-probes-wayback-and-subdomains.md` |
| Active common-prefix subdomain sweep | §16.24 | `osint-probes-wayback-and-subdomains.md` |

## Severity triggers worth knowing before opening a detail file

- **Swagger/OpenAPI spec reachable without auth → HIGH** `LEAKY_API_SPEC`; behind auth but open to any authenticated user → MEDIUM. Probe all 27 paths on every alive webapp, GET (HEAD if rate-limited).
- **GraphQL introspection returns schema without auth → HIGH** `OPEN_GRAPHQL_API`. Field-suggestion ("did you mean") enumeration or batched-query acceptance → MEDIUM. A GraphiQL/Playground/Altair/Apollo Studio UI in HTML is a lower-severity exposure marker.
- **CRITICAL ports:** 445 SMB, 2375 Docker API (unencrypted), 3389 RDP, 6379 Redis, 9200 Elasticsearch, 27017 MongoDB. When Shodan InternetDB returns `vulns[]` for a port, escalate that finding one tier and put the CVE list in evidence. Full 44-row table with per-port rationale: §16.3.
- **Missing headers:** `Strict-Transport-Security` MEDIUM, HIGH on sensitive paths (`/login`, `/signin`, `/sso`, `/admin`, `/auth`); `Content-Security-Policy` MEDIUM; `X-Frame-Options` and `X-Content-Type-Options` LOW; `Referrer-Policy` and `Permissions-Policy` INFO. CSP `frame-ancestors` is the modern replacement for `X-Frame-Options`.
- **Cloud bucket listable → CRITICAL** `PUBLIC_CLOUD_BUCKET`; object-readable but not listable → HIGH `PUBLIC_CLOUD_BUCKET_OBJECT_READ`. Probe HEAD first: 200/301 exists, 403 exists-private, 404 skip.
- **JS sourcemap (`<jsfile>.map`) found → HIGH** `INFO_DISCLOSURE`. Internal-host matches (RFC1918, `*.internal`/`*.corp`/etc., Kubernetes `*.svc`) → MEDIUM each; aggregate per host, a shared internal subdomain is a recon seed.
- **SAML metadata reachable → LOW** `MISCONFIG`, MEDIUM if it leaks internal hostnames or non-public certs; it reveals EntityID, signing certs, SSO URL, NameIDFormat.
- **Email:** DMARC `p=none` → MEDIUM (spoof-feasible); `p=quarantine pct<100` → LOW; `p=reject` with strict alignment → no finding. SPF ending `?all` or with no `all` is permissive; ≥10 SPF mechanisms likely breaks evaluation. RSA-1024 DKIM → MEDIUM. No MTA-STS or no DNSSEC → LOW each.
- **Anonymous invocation** of a Lambda Function URL, Cloud Run, or Cloud Function (IAM auth not enforced) → HIGH.

## Always-on HTTP checks (§16.5) — run on every alive webapp

Cheap and high-signal regardless of Nuclei availability. Match on body content, not status code alone; the detail file gives the exact match logic per path.

- **CRITICAL:** `/.git/config`, `/.env`, `/actuator/env`, `/actuator/heapdump`
- **HIGH:** `/.git/HEAD`, `/phpinfo.php`, `/info.php`, `/_cat/indices`, `/console`, `/manager/html`
- **MEDIUM:** `/server-status`, `/server-info`
- **LOW:** `/.DS_Store`, `/wp-admin/install.php`
- **INFO:** `/.well-known/security.txt` (parse contact + policy)

Also parse `/robots.txt` `Disallow:` paths — they become the next-tier wordlist for that target. Note the Jenkins split: §16.5 lists `/console`, while the curl cookbook (§16.13) and CI/CD table (§16.19) probe `/script` for the Jenkins Groovy console; check both.

## Working principles carried in the detail files

- **Passive + active subdomain enumeration are complementary, not alternatives.** Certificate-transparency sources miss an estimated 20–40% of high-value subdomains (wildcard certs, HTTP-only/self-signed hosts, unpropagated CT logs), so always pair them with the §16.24 common-prefix sweep — one A-record query per host, low detectability. Hits route onward: `vpn.`/`gateway.`/`citrix.` to vendor fingerprinting (§16.16), `api.`/`app.` to the webapp probes, `staging.`/`dev.`/`uat.` to the always-on checks, `intranet.`-style names to a public-intranet finding.
- **Every DNS TXT verification token is a SaaS tenancy** (§16.22) — its own credentials, MFA posture, and data. `autodiscover.<domain>` resolving into Microsoft IP space is definitive proof of M365 Exchange Online tenancy even when MX is obscured by a filtering gateway.
- **SPF `include:` mechanisms and DMARC `rua=`/`ruf=` hosts name the target's SaaS tenants and DMARC vendor** (§16.14); capture the internal reporting mailbox too — it is a phishing target.
- **Origin candidates are only candidates until validated** (§16.15): a historical A record, favicon/JARM match, or auxiliary subdomain IP outside CDN ranges still needs the Host-header probe and a content diff against the live site before it counts as the origin.
- **Vendor CVE/KEV lists (§16.16, §16.19) are point-in-time.** Fingerprint the version first and re-verify KEV status before reporting; an appliance path answering is exposure, not proof of the listed CVE.
- **Takeover fingerprints go stale.** §16.12 is a summary; confirm with Subzy/Subjack against a freshly fetched fingerprint database.
- **Save evidence as you go** (§16.13): body + headers per probe with a SHA-256 manifest, under a dated `evidence/` directory. The cookbook's curl defaults are `-sk -m 10` with status code printed; change the User-Agent per persona.
- **Wayback is not only for JS.** When `*.js` returns empty on a legacy server-rendered site, pivot to `*.asp`/`*.php`/`*.aspx`/`*.jsp`/`*.cgi`/`*.cfm` and config extensions (§16.23); old JS and old config often hold keys and endpoints later removed.

## Detail Files

Open these with `muse.read` when the task reaches that probe set.

- `được lưu kèm trong thư viện cá nhân — §16.1–16.2, §16.4–16.7, §16.9–16.11. Open for any alive-webapp probe run.
- `được lưu kèm trong thư viện cá nhân — §16.3, §16.16–16.19. Open when triaging open ports or fingerprinting a platform.
- `được lưu kèm trong thư viện cá nhân — §16.8, §16.12, §16.20. Open for bucket enumeration, dangling-CNAME checks, or collaboration-platform leaks.
- `được lưu kèm trong thư viện cá nhân — §16.13. Open when it is time to run probes rather than choose them.
- `được lưu kèm trong thư viện cá nhân — §16.14–16.15, §16.21–16.22. Open for domain-level email/DNS posture or CDN bypass work.
- `được lưu kèm trong thư viện cá nhân — §16.23–16.24. Open for historical enumeration or when passive subdomain sources look thin.
