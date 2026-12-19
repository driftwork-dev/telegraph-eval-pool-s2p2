# Evaluation Pool Material Inventory — Season II · Part 2

- **Submitter:** `0x2f3d6ee848dc5db584e880d448c5967e46d8df8d`
- **Snapshot date:** `2026-12-19` (UTC)
- **Network:** Ethereum Sepolia (`chain_id: 11155111`)
- **Admitted / Eligible rows:** **575** (**564** unique `row_hash` values) across **49 canonical intents**
- **Breakdown:** **531** `attested` preference pairs + **44** `unverified` public no-key `truth_source` rows (**33** YAML files in `truth_sources/`)
- **Live verification:** `https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0x2f3d6ee848dc5db584e880d448c5967e46d8df8d`

> Raw `preference_pair` prompts, reference `truth` texts, and answers are **deliberately omitted** from this public repository to avoid leaking evaluation pool material.

| Canonical Intent | Rows | Provenance Class | Authoritative Primary Sources |
|---|---:|---|---|
| `ACADEMIC_SEARCH_GENERAL` | 21 | `attested` | Europe PMC / Crossref DOI (`https://www.ebi.ac.uk/europepmc/`, `https://doi.org/`) |
| `AGENT_TASK_GENERAL` | 9 | `attested` | Authoritative tool-use & safety specs (GLEIF, ClinicalTrials, CISA, MDN, OWASP, Telegraph MCP) |
| `AIR_QUALITY_INDEX_GENERAL` | 20 | `attested` | Open-Meteo Air Quality API (`https://air-quality-api.open-meteo.com/v1/air-quality`) — 20 global cities |
| `API_HEALTH_CHECK_GENERAL` | 10 | `attested` | Live REST/JSON payload & nullability checks (Blockscout, Google DoH, Open-Meteo, DefiLlama, USGS, NOAA, urlscan, GitHub, PyPI) |
| `ASSET_RESERVE_ATTESTATION_GENERAL` | 12 | `attested` | DefiLlama Stablecoins API (`https://stablecoins.llama.fi/stablecoins?includePrices=true`) with PoR limitation flags |
| `CLOUD_RESOURCE_USAGE_GENERAL` | 9 | `attested` | Linux kernel, Kubernetes, PostgreSQL, Docker, AWS docs |
| `CODE_PATCH_VERIFY_GENERAL` | 10 | `attested` | MITRE CWE, MDN, Node.js Crypto docs |
| `CODE_REVIEW_GENERAL` | 15 | `attested` | MITRE CWE, MDN, Node.js Crypto, Python docs |
| `CONTENT_EXTRACTION_GENERAL` | 22 | `attested` | ClinicalTrials.gov API v2 & SEC EDGAR submissions JSON |
| `CONTENT_VERIFICATION_GENERAL` | 11 | `attested` | IETF RFC 9110/3339/8446/3629/1912/9111, NIST FIPS 180-4, EIP-191, OSI MIT |
| `CORPORATE_REGISTRY_LOOKUP_GENERAL` | 34 | `attested` | GLEIF LEI API, Brønnøysund (NO), ARES (CZ), PRH YTJ (FI) |
| `CRYPTO_PRICE_USD` | 11 | `unverified` | Truth sources (11): Binance, Bitstamp, Coinbase v2, Coinbase Exchange, CoinGecko, Coinpaprika, Gemini, Kraken, Blockchain.info, Bitfinex, Bybit |
| `CURRENCY_EXCHANGE_CONVERT` | 3 | `unverified` | Truth sources (3): FloatRates, Frankfurter v1, ExchangeRate-API Open |
| `CVE_LOOKUP_CVSS` | 5 | `unverified` | Truth sources (5): CISA KEV, FIRST EPSS, NIST NVD 2.0, CIRCL CVE 5.1, OSV.dev |
| `DNS_RECORD_LOOKUP_GENERAL` | 22 | `attested` | Google Public DNS over HTTPS (`https://dns.google/resolve`) — A, MX, NS, TXT, CAA |
| `EMAIL_SECURITY_GENERAL` | 12 | `attested` | Google DoH SPF (`v=spf1`) and `_dmarc` TXT policy records (incl. absent-DMARC edge case) |
| `ENTITY_EXTRACTION_GENERAL` | 8 | `attested` | PubChem PUG REST API (`https://pubchem.ncbi.nlm.nih.gov/`) |
| `FACT_CHECK_GENERAL` | 20 | `attested` | OpenFDA Drug Label API & UniProtKB reviewed human entries |
| `FARE_RULE_VERIFY_GENERAL` | 9 | `attested` | US DOT 14 CFR 259.5, DOT Refund Rules, EU261, Montreal Convention |
| `FINANCIAL_DATA_GENERAL` | 12 | `attested` | SEC EDGAR XBRL CompanyFacts API (`https://data.sec.gov/api/xbrl/companyfacts/`) with stale-tag flags |
| `FX_NOW_CAD` | 5 | `unverified` | Truth sources (5): Bank of Canada Valet, ECB SDMX EXR, FloatRates, Frankfurter v1, ExchangeRate-API Open |
| `FX_NOW_EUR` | 4 | `unverified` | Truth sources (4): ECB SDMX EXR, FloatRates, Frankfurter v1, ExchangeRate-API Open |
| `FX_NOW_SEK` | 4 | `unverified` | Truth sources (4): ECB SDMX EXR, FloatRates, Frankfurter v1, ExchangeRate-API Open |
| `GAS_PRICE_GENERAL` | 4 | `attested` | Blockscout ETH v2 stats + publicnode EVM RPC `eth_gasPrice` (Ethereum, Arbitrum, Polygon) |
| `LANGUAGE_GENERATION_GENERAL` | 8 | `attested` | MDN, RFC 9110, OpenFDA, Conventional Commits, GLEIF, CISA, curl, OSI |
| `MACRO_ECONOMIC_INDICATOR_GENERAL` | 20 | `attested` | ECB Data API (MRR, DFR, HICP), US BLS Public API v1 (CPI-U, UNRATE, Payrolls), Eurostat API |
| `MALWARE_DETECTION_HASH` | 1 | `unverified` | Truth source (1): CIRCL Hashlookup NSRL/RDS SHA-256 known-file API |
| `ONCHAIN_METRIC_VERIFY_GENERAL` | 13 | `attested` | Block-pinned `eth_getBalance` & `eth_getTransactionCount` via publicnode RPC (Ethereum, Arbitrum, Polygon) |
| `QUESTION_ANSWERING_GENERAL` | 30 | `attested` | USGS Earthquake Catalog GeoJSON events (15) + npm/PyPI package registry metadata (15) |
| `REGULATORY_FILING_MONITOR_GENERAL` | 20 | `attested` | SEC EDGAR Submissions API (`https://data.sec.gov/submissions/`) |
| `RESEARCH_QUERY_GENERAL` | 16 | `attested` | ClinicalTrials.gov API v2 (`https://clinicaltrials.gov/api/v2/studies`) |
| `RESEARCH_SYNTHESIS_GENERAL` | 6 | `attested` | OpenAlex multi-paper synthesis across 6 scientific/engineering topics (24 papers) |
| `SECURITY_REVIEW_GENERAL` | 30 | `attested` | GitHub Security Advisories API (`https://api.github.com/advisories`) — 30 2026 critical/high advisories (incl. unscored CVSS edge case) |
| `SEMANTIC_SIMILARITY_GENERAL` | 9 | `attested` | GLEIF, MDN, RFC 9111, NVD, ECB, PubChem, POSIX docs |
| `SLA_COMPLIANCE_GENERAL` | 8 | `attested` | Google SRE SLO handbook arithmetic audits (uptime budgets & P1 resolution SLAs) |
| `SSL_VERIFICATION_CERT` | 1 | `unverified` | Truth source (1): Qualys SSL Labs API v3 (cached) |
| `STOCK_PRICE_US_EQUITY` | 2 | `unverified` | Truth sources (2): Yahoo Finance v8 Chart API (`query1` and `query2`) |
| `STORM_ALERT_GENERAL` | 18 | `attested` | US National Weather Service active alerts (`https://api.weather.gov/alerts/active`) — 18 severe/moderate bulletins |
| `TEXT_GENERATION_GENERAL` | 8 | `attested` | GLEIF, MITRE CWE, Anjoman docs, Kubernetes, Python, Linux kernel, Europe PMC |
| `TEXT_SUMMARIZATION_GENERAL` | 12 | `attested` | OpenFDA prescribing labels (6) & ClinicalTrials.gov records (6) embedded excerpts |
| `THREAT_INTELLIGENCE_INDICATOR` | 2 | `unverified` | Truth sources (2): CISA KEV Feed, abuse.ch Feodo Tracker Recommended C2 IP Blocklist |
| `THREAT_IP_REPUTATION_GENERAL` | 1 | `attested` | abuse.ch Feodo Tracker recommended botnet C2 IP blocklist |
| `URL_SAFE_GENERAL` | 8 | `attested` | urlscan.io search metadata (`https://urlscan.io/api/v1/search/`) with blocklist-limitation caveats |
| `URL_SCAN_VERDICT` | 1 | `unverified` | Truth source (1): urlscan.io Public Search API |
| `VENDOR_VERIFY_GENERAL` | 20 | `attested` | GLEIF LEI API (lapsed/inactive traps) & SEC EDGAR CIK/EIN verification |
| `VULNERABILITY_TRIAGE_GENERAL` | 18 | `attested` | CISA KEV Catalog + FIRST EPSS + NIST NVD |
| `WEATHER_CHECK_TEMPERATURE` | 5 | `unverified` | Truth sources (5): MET Norway, Bright Sky (DWD), wttr.in, Open-Meteo, NWS station observations |
| `WEATHER_FORECAST_GENERAL` | 14 | `attested` | Open-Meteo 48-hour daily forecast API (`https://api.open-meteo.com/v1/forecast`) — 14 cities |
| `WEATHER_FORECAST_VERIFY_GENERAL` | 12 | `attested` | Open-Meteo observed past-day verification (12 cities: close hits vs busted forecasts) |

## Stuck 2/3 Pools Activated

Prior to submission on 2026-12-19, seven judgment intents had only 2 eligible contributors (`min_submitters = 3`): `AGENT_TASK_GENERAL`, `CLOUD_RESOURCE_USAGE_GENERAL`, `CONTENT_VERIFICATION_GENERAL`, `FARE_RULE_VERIFY_GENERAL`, `LANGUAGE_GENERATION_GENERAL`, `SEMANTIC_SIMILARITY_GENERAL`, and `TEXT_GENERATION_GENERAL`. Adding this independent contributor supplies the 3rd distinct submitter required to activate those pools on epoch freeze.

## Excluded / Rejected Rows Disclosure

- 52 `near_duplicate` rejections occurred only in the earliest Phase 1 upload batches before prompt-template diversification; Phase 2 (264 rows) and truth-source wave 3 (15 rows) recorded **0 rejections and 0 duplicates**.
- 4 `source_url_rejected` truth-source rows came from a single mutable CDN descriptor (`fx_fawaz_cdn.yaml` using `@latest`), excluded from this repository.
