# Evaluation Pool Material Inventory — Season II · Part 2

- **Submitter:** `0x2f3d6ee848dc5db584e880d448c5967e46d8df8d`
- **Snapshot date:** `2026-12-19` (UTC)
- **Network:** Ethereum Sepolia (`chain_id: 11155111`)
- **Admitted / Eligible rows:** **285** across **28 canonical intents**
- **Live verification:** `https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0x2f3d6ee848dc5db584e880d448c5967e46d8df8d`

> Raw `preference_pair` prompts, reference `truth` texts, and answers are **deliberately omitted** from this public repository to avoid leaking evaluation pool material.

| Canonical Intent | Rows | Provenance Class | Authoritative Primary Sources |
|---|---:|---|---|
| `ACADEMIC_SEARCH_GENERAL` | 21 | `attested` | Europe PMC / Crossref DOI (`https://www.ebi.ac.uk/europepmc/`, `https://doi.org/`) |
| `AGENT_TASK_GENERAL` | 9 | `attested` | Authoritative tool-use & safety specs (GLEIF, ClinicalTrials, CISA, MDN, OWASP, Telegraph MCP) |
| `CLOUD_RESOURCE_USAGE_GENERAL` | 9 | `attested` | Linux kernel, Kubernetes, PostgreSQL, Docker, AWS docs |
| `CODE_PATCH_VERIFY_GENERAL` | 10 | `attested` | MITRE CWE, MDN, Node.js Crypto docs |
| `CODE_REVIEW_GENERAL` | 15 | `attested` | MITRE CWE, MDN, Node.js Crypto, Python docs |
| `CONTENT_EXTRACTION_GENERAL` | 22 | `attested` | ClinicalTrials.gov API v2 & SEC EDGAR submissions JSON |
| `CONTENT_VERIFICATION_GENERAL` | 9 | `attested` | IETF RFC 9110/3339/8446/3629/1912/9111, NIST FIPS 180-4, EIP-191, OSI MIT |
| `CORPORATE_REGISTRY_LOOKUP_GENERAL` | 34 | `attested` | GLEIF LEI API, Brønnøysund (NO), ARES (CZ), PRH YTJ (FI) |
| `CRYPTO_PRICE_USD` | 4 | `unverified` | Truth sources: Bitstamp, Gemini, Binance, Coinpaprika |
| `CURRENCY_EXCHANGE_CONVERT` | 1 | `unverified` | Truth source: FloatRates |
| `CVE_LOOKUP_CVSS` | 2 | `unverified` | Truth sources: FIRST EPSS, CISA KEV |
| `ENTITY_EXTRACTION_GENERAL` | 8 | `attested` | PubChem PUG REST API (`https://pubchem.ncbi.nlm.nih.gov/`) |
| `FACT_CHECK_GENERAL` | 20 | `attested` | OpenFDA Drug Label API & UniProtKB reviewed human entries |
| `FARE_RULE_VERIFY_GENERAL` | 9 | `attested` | US DOT 14 CFR 259.5, DOT Refund Rules, EU261, Montreal Convention |
| `FX_NOW_CAD` | 3 | `unverified` | Truth sources: Bank of Canada Valet, ECB SDMX EXR, FloatRates |
| `FX_NOW_EUR` | 2 | `unverified` | Truth sources: ECB SDMX EXR, FloatRates |
| `FX_NOW_SEK` | 2 | `unverified` | Truth sources: ECB SDMX EXR, FloatRates |
| `LANGUAGE_GENERATION_GENERAL` | 8 | `attested` | MDN, RFC 9110, OpenFDA, Conventional Commits, GLEIF, CISA, curl, OSI |
| `REGULATORY_FILING_MONITOR_GENERAL` | 20 | `attested` | SEC EDGAR Submissions API (`https://data.sec.gov/submissions/`) |
| `RESEARCH_QUERY_GENERAL` | 16 | `attested` | ClinicalTrials.gov API v2 (`https://clinicaltrials.gov/api/v2/studies`) |
| `SEMANTIC_SIMILARITY_GENERAL` | 9 | `attested` | GLEIF, MDN, RFC 9111, NVD, ECB, PubChem, POSIX docs |
| `SSL_VERIFICATION_CERT` | 1 | `unverified` | Truth source: Qualys SSL Labs API v3 |
| `STOCK_PRICE_US_EQUITY` | 1 | `unverified` | Truth source: Yahoo Finance v8 Chart API |
| `TEXT_GENERATION_GENERAL` | 8 | `attested` | GLEIF, MITRE CWE, Anjoman docs, Kubernetes, Python, Linux kernel, Europe PMC |
| `THREAT_INTELLIGENCE_INDICATOR` | 1 | `unverified` | Truth source: CISA KEV Feed |
| `VENDOR_VERIFY_GENERAL` | 20 | `attested` | GLEIF LEI API (lapsed/inactive traps) & SEC EDGAR CIK/EIN verification |
| `VULNERABILITY_TRIAGE_GENERAL` | 18 | `attested` | CISA KEV Catalog + FIRST EPSS + NIST NVD |
| `WEATHER_CHECK_TEMPERATURE` | 3 | `unverified` | Truth sources: MET Norway, Bright Sky (DWD), wttr.in |

## Stuck 2/3 Pools Activated

Prior to submission on 2026-12-19, seven judgment intents had only 2 eligible contributors (`min_submitters = 3`): `AGENT_TASK_GENERAL`, `CLOUD_RESOURCE_USAGE_GENERAL`, `CONTENT_VERIFICATION_GENERAL`, `FARE_RULE_VERIFY_GENERAL`, `LANGUAGE_GENERATION_GENERAL`, `SEMANTIC_SIMILARITY_GENERAL`, and `TEXT_GENERATION_GENERAL`. Adding this independent contributor supplies the 3rd distinct submitter required to activate those pools on epoch freeze.
