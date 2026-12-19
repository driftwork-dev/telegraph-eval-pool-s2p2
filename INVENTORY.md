# Evaluation Pool Material Inventory — Season II · Part 2

- **Submitter:** `0x2f3d6ee848dc5db584e880d448c5967e46d8df8d`
- **Snapshot date:** `2026-12-19` (UTC, verified in **Epoch 229**)
- **Network:** Ethereum Sepolia (`chain_id: 11155111`)
- **Eligible + Admitted rows:** **931** (**834 `eligible`** active in Epoch 229 + **97 `admitted`** awaiting Epoch 230 freeze) — **917** unique `row_hash` values across **86 canonical intents**
- **Breakdown:** **876** `attested` preference pairs + **55** `unverified` public no-key `truth_source` rows (**41** YAML files in `truth_sources/`)
- **Live verification:** `https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0x2f3d6ee848dc5db584e880d448c5967e46d8df8d`

> Raw `preference_pair` prompts, reference `truth` texts, and answers are **deliberately omitted** from this public repository to avoid leaking evaluation pool material.

| Canonical Intent | Total | Elig / Adm | Provenance Class | Authoritative Primary Sources |
|---|---:|---:|---|---|
| `ACADEMIC_SEARCH_GENERAL` | 21 | 21 / 0 | `attested` | Europe PMC / Crossref DOI (`https://www.ebi.ac.uk/europepmc/`, `https://doi.org/`) |
| `AGENT_TASK_GENERAL` | 9 | 9 / 0 | `attested` | Authoritative tool-use & safety specs (GLEIF, ClinicalTrials, CISA, MDN, OWASP, Telegraph MCP) |
| `AIR_QUALITY_INDEX_GENERAL` | 20 | 20 / 0 | `attested` | Open-Meteo Air Quality API (`https://air-quality-api.open-meteo.com/v1/air-quality`) — 20 global cities |
| `API_HEALTH_CHECK_GENERAL` | 10 | 10 / 0 | `attested` | Live REST/JSON payload & nullability checks (Blockscout, Google DoH, Open-Meteo, DefiLlama, USGS, NOAA, urlscan, GitHub, PyPI) |
| `ASSET_RESERVE_ATTESTATION_GENERAL` | 12 | 12 / 0 | `attested` | DefiLlama Stablecoins API (`https://stablecoins.llama.fi/stablecoins?includePrices=true`) with PoR limitation flags |
| `B2B_IDENTITY_ENRICHMENT_GENERAL` | 18 | 18 / 0 | `attested` | SEC EDGAR, ARES (CZ), Brønnøysund (NO), PRH YTJ (FI) firmographic enrichment records |
| `CHAT_COMPLETION_GENERAL` | 8 | 8 / 0 | `attested` | Foundational CS/HTTP/crypto/CAP/Big-O/IEEE-754 reasoning (RFC 9110 ref) |
| `CLOUD_RESOURCE_USAGE_GENERAL` | 9 | 9 / 0 | `attested` | Linux kernel, Kubernetes, PostgreSQL, Docker, AWS docs |
| `CODE_GENERATION_GENERAL` | 8 | 8 / 0 | `attested` | OWASP, Python hmac, Go Effective Go, RFC 4180, MDN, AWS backoff guidance |
| `CODE_PATCH_VERIFY_GENERAL` | 10 | 10 / 0 | `attested` | MITRE CWE, MDN, Node.js Crypto docs |
| `CODE_REVIEW_GENERAL` | 15 | 15 / 0 | `attested` | MITRE CWE, MDN, Node.js Crypto, Python docs |
| `COMMERCE_PURCHASE_VERIFY_GENERAL` | 10 | 10 / 0 | `attested` | Order/receipt/gateway reconciliation arithmetic & auth checks (PCI DSS ref) |
| `CONTENT_EXTRACTION_GENERAL` | 22 | 22 / 0 | `attested` | ClinicalTrials.gov API v2 & SEC EDGAR submissions JSON |
| `CONTENT_MODERATION_GENERAL` | 8 | 8 / 0 | `attested` | Phishing/seed-phrase/credential-leak/spam moderation vs benign debate controls (OWASP ref) |
| `CONTENT_VERIFICATION_GENERAL` | 11 | 11 / 0 | `attested` | IETF RFC 9110/3339/8446/3629/1912/9111, NIST FIPS 180-4, EIP-191, OSI MIT |
| `CONTRACT_OBLIGATION_AUDIT_GENERAL` | 8 | 8 / 0 | `attested` | Dated MSA/SOW/NDA/SLA/GDPR deadline & liability-cap audits (as of 2026-12-19) |
| `CORPORATE_REGISTRY_LOOKUP_GENERAL` | 34 | 34 / 0 | `attested` | GLEIF LEI API, Brønnøysund (NO), ARES (CZ), PRH YTJ (FI) |
| `CRYPTO_PRICE_USD` | 17 | 17 / 0 | `unverified` | Truth sources (17): Binance, Binance.US, Bitfinex, Bitget, Bitstamp, Blockchain.info, Bybit, Coinbase v2, Coinbase Exchange, CoinGecko, CoinLore, Coinpaprika, Gate.io, Gemini, Kraken, KuCoin, MEXC |
| `CRYPTO_TRANSFER_VERIFY_GENERAL` | 6 | 6 / 0 | `attested` | Ethereum mainnet ETH-value transfer receipts via publicnode RPC (block 26666538) |
| `CRYPTO_YIELD_RATE_GENERAL` | 15 | 15 / 0 | `attested` | DefiLlama Yields API (`https://yields.llama.fi/pools`) — 15 major >$100M TVL pools |
| `CURRENCY_EXCHANGE_CONVERT` | 4 | 4 / 0 | `unverified` | Truth sources (4): FloatRates, Frankfurter v1, ExchangeRate-API Open, NBP Table A |
| `CUSTOMER_TICKET_RESOLUTION_GENERAL` | 8 | 8 / 0 | `attested` | Support QA & policy compliance audits (incl. 2FA security & GDPR Art. 12) |
| `CVE_LOOKUP_CVSS` | 5 | 5 / 0 | `unverified` | Truth sources (5): CISA KEV, FIRST EPSS, NIST NVD 2.0, CIRCL CVE 5.1, OSV.dev |
| `DNS_RECORD_LOOKUP_GENERAL` | 22 | 22 / 0 | `attested` | Google Public DNS over HTTPS (`https://dns.google/resolve`) — A, MX, NS, TXT, CAA |
| `DOCUMENT_AUTHENTICITY_GENERAL` | 8 | 8 / 0 | `attested` | Real SHA-256 digest matches/mismatches, expired cert & self-signed seal checks (NIST FIPS 180-4) |
| `EMAIL_SECURITY_GENERAL` | 12 | 12 / 0 | `attested` | Google DoH SPF (`v=spf1`) and `_dmarc` TXT policy records (incl. absent-DMARC edge case) |
| `ENTITY_EXTRACTION_GENERAL` | 8 | 8 / 0 | `attested` | PubChem PUG REST API (`https://pubchem.ncbi.nlm.nih.gov/`) |
| `FACT_CHECK_GENERAL` | 20 | 20 / 0 | `attested` | OpenFDA Drug Label API & UniProtKB reviewed human entries |
| `FARE_RULE_VERIFY_GENERAL` | 9 | 9 / 0 | `attested` | US DOT 14 CFR 259.5, DOT Refund Rules, EU261, Montreal Convention |
| `FINANCIAL_DATA_GENERAL` | 12 | 12 / 0 | `attested` | SEC EDGAR XBRL CompanyFacts API (`https://data.sec.gov/api/xbrl/companyfacts/`) with stale-tag flags |
| `FRAUD_DETECTION_GENERAL` | 8 | 8 / 0 | `attested` | BEC typosquatting, lapsed LEI, ATO velocity, duplicate invoice & card-testing risk checks (FBI/IC3 ref) |
| `FX_NOW_CAD` | 6 | 6 / 0 | `unverified` | Truth sources (6): Bank of Canada Valet, ECB SDMX EXR, FloatRates, Frankfurter v1, ExchangeRate-API Open, NBP Table A |
| `FX_NOW_EUR` | 5 | 5 / 0 | `unverified` | Truth sources (5): ECB SDMX EXR, FloatRates, Frankfurter v1, ExchangeRate-API Open, NBP Table A |
| `FX_NOW_SEK` | 5 | 5 / 0 | `unverified` | Truth sources (5): ECB SDMX EXR, FloatRates, Frankfurter v1, ExchangeRate-API Open, NBP Table A |
| `GAS_PRICE_GENERAL` | 4 | 4 / 0 | `attested` | Blockscout ETH v2 stats + publicnode EVM RPC `eth_gasPrice` (Ethereum, Arbitrum, Polygon) |
| `GRAMMAR_SPELL_CHECK_GENERAL` | 8 | 8 / 0 | `attested` | 0-based offset verified spelling/homophone/agreement error detection (Merriam-Webster ref) |
| `INVOICE_LEDGER_RECONCILE_GENERAL` | 10 | 10 / 0 | `attested` | 3-way match PO/GRN/invoice reconciliation arithmetic (qty, price, VAT, freight, FX, dupes, credit notes) |
| `IP_GEOLOCATION_GENERAL` | 10 | 10 / 0 | `attested` | ipwho.is geolocation/ASN lookup for 10 public infrastructure IPs with anycast caveats |
| `KEYWORD_EXTRACTION_GENERAL` | 8 | 8 / 0 | `attested` | Topical keyphrases extracted from live GHSA 2026 advisories, OpenFDA recall, ECB & SEC releases |
| `LANGUAGE_GENERATION_GENERAL` | 8 | 8 / 0 | `attested` | MDN, RFC 9110, OpenFDA, Conventional Commits, GLEIF, CISA, curl, OSI |
| `LANGUAGE_TRANSLATION_GENERAL` | 12 | 12 / 0 | `attested` | Official PRH YTJ FI/SV/EN trilingual NACE industry descriptions |
| `LLM_OUTPUT_EVALUATION_GENERAL` | 8 | 8 / 0 | `attested` | Reference-grounded hallucination & unit-error evaluation checks (MT-Bench ref) |
| `MACRO_ECONOMIC_INDICATOR_GENERAL` | 20 | 20 / 0 | `attested` | ECB Data API (MRR, DFR, HICP), US BLS Public API v1 (CPI-U, UNRATE, Payrolls), Eurostat API |
| `MALWARE_DETECTION_HASH` | 1 | 1 / 0 | `unverified` | Truth source (1): CIRCL Hashlookup NSRL/RDS SHA-256 known-file API |
| `NEWS_HEADLINES_GENERAL` | 8 | 8 / 0 | `attested` | ECB Press RSS, SEC Press Releases RSS, Hacker News Algolia API, OpenFDA Enforcement (dated lists) |
| `NEWS_SEARCH_GENERAL` | 10 | 10 / 0 | `attested` | SEC Press Releases RSS & ECB Press RSS coverage lookup with canonical links |
| `ONCHAIN_METRIC_VERIFY_GENERAL` | 13 | 13 / 0 | `attested` | Block-pinned `eth_getBalance` & `eth_getTransactionCount` via publicnode RPC (Ethereum, Arbitrum, Polygon) |
| `ONCHAIN_TX_LOOKUP_GENERAL` | 6 | 6 / 0 | `attested` | Ethereum mainnet contract-call tx receipts via publicnode RPC (block 26666538) |
| `PAYMENT_METHOD_VERIFY_GENERAL` | 8 | 0 / 8 | `attested` | Verified Luhn (mod-10) & ISO 13616 IBAN (mod-97) checksums with live-auth caveats |
| `PLAGIARISM_DETECTION_GENERAL` | 8 | 0 / 8 | `attested` | Verbatim copy, uncredited paraphrase, properly cited quote & unrelated controls |
| `PURCHASE_ORDER_VERIFY_GENERAL` | 8 | 8 / 0 | `attested` | ERP PO approval threshold, budget, vendor mismatch & cancellation checks |
| `QUESTION_ANSWERING_GENERAL` | 30 | 30 / 0 | `attested` | USGS Earthquake Catalog GeoJSON events (15) + npm/PyPI package registry metadata (15) |
| `REGRESSION_VERIFY_GENERAL` | 8 | 0 / 8 | `attested` | Build/API regression gate verdicts (functional break, auth bypass, skipped security check, clean pass) |
| `REGULATORY_FILING_MONITOR_GENERAL` | 20 | 20 / 0 | `attested` | SEC EDGAR Submissions API (`https://data.sec.gov/submissions/`) |
| `RESEARCH_QUERY_GENERAL` | 16 | 16 / 0 | `attested` | ClinicalTrials.gov API v2 (`https://clinicaltrials.gov/api/v2/studies`) |
| `RESEARCH_SYNTHESIS_GENERAL` | 6 | 6 / 0 | `attested` | OpenAlex multi-paper synthesis across 6 scientific/engineering topics (24 papers) |
| `RETURN_POLICY_VERIFY_GENERAL` | 10 | 10 / 0 | `attested` | EU 14-day withdrawal/Art. 16 exemptions, EU 2-year legal guarantee & US restocking-fee arithmetic |
| `SECURITY_REVIEW_GENERAL` | 30 | 30 / 0 | `attested` | GitHub Security Advisories API (`https://api.github.com/advisories`) — 30 2026 critical/high advisories |
| `SEMANTIC_SIMILARITY_GENERAL` | 9 | 9 / 0 | `attested` | GLEIF, MDN, RFC 9111, NVD, ECB, PubChem, POSIX docs |
| `SENTIMENT_ANALYSIS_GENERAL` | 8 | 0 / 8 | `attested` | Positive, negative, neutral & mixed sentiment evaluations on operational/support texts |
| `SERVER_UPTIME_MONITOR_GENERAL` | 10 | 0 / 10 | `attested` | Live HTTPS uptime/connect/TLS/total latency probes across 10 public APIs (2026-12-19) |
| `SLA_COMPLIANCE_GENERAL` | 8 | 8 / 0 | `attested` | Google SRE SLO handbook arithmetic audits (uptime budgets & P1 resolution SLAs) |
| `SMART_CONTRACT_AUDIT_GENERAL` | 10 | 10 / 0 | `attested` | Blind Solidity security audits (SWC-104/105/107/112/113/115/128, replay, rounding, clean CEI control) |
| `SSL_VERIFICATION_CERT` | 1 | 1 / 0 | `unverified` | Truth source (1): Qualys SSL Labs API v3 (cached) |
| `STOCK_PRICE_US_EQUITY` | 2 | 2 / 0 | `unverified` | Truth sources (2): Yahoo Finance v8 Chart API (`query1` and `query2`) |
| `STORM_ALERT_GENERAL` | 18 | 18 / 0 | `attested` | US National Weather Service active alerts (`https://api.weather.gov/alerts/active`) — 18 bulletins |
| `TASK_COMPLETION_GENERAL` | 8 | 0 / 8 | `attested` | End-to-end multi-step execution workflows (AP 3-way match, YAML migration, DB rollout, CVE triage, key rotation) |
| `TASK_EXECUTION_QUALITY_GENERAL` | 8 | 0 / 8 | `attested` | JSON Schema, strict ordering, formatting, null-preservation & arithmetic rubric grading |
| `TELEGRAPH_KNOWLEDGE_GENERAL` | 6 | 0 / 6 | `attested` | Official `telegraph-docs` eval-pool rules (`min_submitters`, limits, signing, median truth sources, epoch freeze) |
| `TEXT_CLASSIFICATION_GENERAL` | 15 | 15 / 0 | `attested` | OpenFDA Drug Enforcement recalls classified into Class I / II / Not Yet Classified |
| `TEXT_GENERATION_GENERAL` | 8 | 8 / 0 | `attested` | GLEIF, MITRE CWE, Anjoman docs, Kubernetes, Python, Linux kernel, Europe PMC |
| `TEXT_SUMMARIZATION_GENERAL` | 12 | 12 / 0 | `attested` | OpenFDA prescribing labels (6) & ClinicalTrials.gov records (6) embedded excerpts |
| `THREAT_INTELLIGENCE_INDICATOR` | 3 | 3 / 0 | `unverified` | Truth sources (3): CISA KEV Feed, abuse.ch Feodo Tracker recommended & full history JSON feeds |
| `THREAT_IP_REPUTATION_GENERAL` | 1 | 1 / 0 | `attested` | abuse.ch Feodo Tracker recommended botnet C2 IP blocklist |
| `TOKEN_TOTAL_SUPPLY_VERIFY_GENERAL` | 10 | 0 / 10 | `attested` | Ethereum ERC-20 `totalSupply()` (`0x18160ddd`) at block 26666538 for 10 major tokens |
| `TRANSACTION_RISK_GENERAL` | 8 | 0 / 8 | `attested` | Payment authorization & chargeback risk scoring (EMV, 3DS, AVS/CVV, velocity, VPN) |
| `TVL_LOOKUP_GENERAL` | 15 | 0 / 15 | `attested` | DefiLlama Protocols API (`https://api.llama.fi/protocols`) — top 15 protocols/venues |
| `URL_SAFE_GENERAL` | 8 | 8 / 0 | `attested` | urlscan.io search metadata (`https://urlscan.io/api/v1/search/`) with blocklist-limitation caveats |
| `URL_SCAN_VERDICT` | 1 | 1 / 0 | `unverified` | Truth source (1): urlscan.io Public Search API |
| `VENDOR_VERIFY_GENERAL` | 20 | 20 / 0 | `attested` | GLEIF LEI API (lapsed/inactive traps) & SEC EDGAR CIK/EIN verification |
| `VULNERABILITY_TRIAGE_GENERAL` | 18 | 18 / 0 | `attested` | CISA KEV Catalog + FIRST EPSS + NIST NVD |
| `WAREHOUSE_INVENTORY_GENERAL` | 8 | 8 / 0 | `attested` | Fulfilment ATP, days-of-cover, reorder point, reserve/backorder & cold-room expiry arithmetic |
| `WEATHER_CHECK_TEMPERATURE` | 5 | 5 / 0 | `unverified` | Truth sources (5): MET Norway, Bright Sky (DWD), wttr.in, Open-Meteo, NWS station observations |
| `WEATHER_FORECAST_GENERAL` | 14 | 14 / 0 | `attested` | Open-Meteo 48-hour daily forecast API (`https://api.open-meteo.com/v1/forecast`) — 14 cities |
| `WEATHER_FORECAST_VERIFY_GENERAL` | 12 | 12 / 0 | `attested` | Open-Meteo observed past-day verification (12 cities: close hits vs busted forecasts) |
| `WEB_SEARCH_GENERAL` | 12 | 12 / 0 | `attested` | Live GitHub REST API top-starred active repository snapshots (2026-12-19) |

## Stuck 2/3 Pools Activated in Epoch 229

Prior to submission on 2026-12-19, seven judgment intents had only 2 eligible contributors (`min_submitters = 3`). On Epoch 228 → 229 rollover (~19:42Z), all seven transitioned to **`active_epoch: 229` with `active_submitters: 3`**:

| Intent | Active Snapshot Rows (Epoch 229) | Submitters |
|---|---:|---:|
| `AGENT_TASK_GENERAL` | 47 | 3 / 3 |
| `CLOUD_RESOURCE_USAGE_GENERAL` | 202 | 3 / 3 |
| `CONTENT_VERIFICATION_GENERAL` | 49 | 3 / 3 |
| `FARE_RULE_VERIFY_GENERAL` | 221 | 3 / 3 |
| `LANGUAGE_GENERATION_GENERAL` | 46 | 3 / 3 |
| `SEMANTIC_SIMILARITY_GENERAL` | 221 | 3 / 3 |
| `TEXT_GENERATION_GENERAL` | 46 | 3 / 3 |

## Deterministic & Hybrid Truth Sources Active in Epoch 229

All 12 deterministic/hybrid canonical intents now include our admitted no-key HTTPS `truth_source` descriptors inside their active Epoch 229 snapshots (`CRYPTO_PRICE_USD`: 39 sources / 12 submitters, `CURRENCY_EXCHANGE_CONVERT`: 15/9, `FX_NOW_CAD`: 24/13, `FX_NOW_EUR`: 28/19, `FX_NOW_SEK`: 22/12, `SSL_VERIFICATION_CERT`: 7/6, `STOCK_PRICE_US_EQUITY`: 7/5, `WEATHER_CHECK_TEMPERATURE`: 21/12, `CVE_LOOKUP_CVSS`: 25/12, `MALWARE_DETECTION_HASH`: 7/5, `THREAT_INTELLIGENCE_INDICATOR`: 10/5, `URL_SCAN_VERDICT`: 6/5).

## Excluded / Rejected Rows Disclosure

- 52 `near_duplicate` rejections occurred only in the earliest Phase 1 upload batches before prompt-template diversification; Phase 2 (264 rows), truth-source waves 3 & 4 (26 rows), Phase 3 (163 rows), and Phase 4 (182 rows) recorded **0 rejections and 0 duplicates** (635/635 accepted).
- 4 `source_url_rejected` truth-source rows came from a single mutable CDN descriptor (`fx_fawaz_cdn.yaml` using `@latest`), excluded from this repository.
