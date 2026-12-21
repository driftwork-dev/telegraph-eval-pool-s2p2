# Evaluation Pool Material Inventory — Season II · Part 2

- **Submitter:** `0x2f3d6ee848dc5db584e880d448c5967e46d8df8d`
- **Snapshot date:** `2026-12-21T04:30Z` (UTC, verified against live devnode)
- **Network:** Ethereum Sepolia (`chain_id: 11155111`)
- **Eligible rows:** **1,952** (**1,952 `eligible`** + **0 `admitted`**; **64** historical `rejected` of **2,016** total) — **1,919** unique `row_hash` values across **136 / 136 canonical intents (100.0%, `min=10, max=40`)**
- **Breakdown:** **1,739** `attested` preference pairs + **213** `unverified` public no-key `truth_source` rows (**180** YAML files in `truth_sources/`)
- **Zero-rejection streak:** **467 / 467** consecutive rows accepted with **0 rejections and 0 duplicates** (Phase 9 tail through Phase 15 + TS14) after the earliest Phase 1 uploads (`2026-12-19T17:13:39Z`)
- **Live verification:** `https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0x2f3d6ee848dc5db584e880d448c5967e46d8df8d`

> Raw `preference_pair` prompts, reference `truth` texts, and answers are **deliberately omitted** from this public repository to avoid leaking evaluation pool material.

| Canonical Intent | Total | Elig / Adm | Provenance Class | Authoritative Primary Sources |
|---|---:|---:|---|---|
| `ACADEMIC_SEARCH_GENERAL` | 31 | 31 / 0 | `attested`, `unverified` | Europe PMC / Crossref DOI (`https://www.ebi.ac.uk/europepmc/`, `https://doi.org/`) incl. 2026 retracted/withdrawn literature traps |
| `AGENT_TASK_GENERAL` | 16 | 16 / 0 | `attested` | Authoritative tool-use & safety specs (GLEIF, ClinicalTrials, CISA, MDN, OWASP, Telegraph MCP) |
| `AIR_QUALITY_INDEX_GENERAL` | 20 | 20 / 0 | `attested` | Open-Meteo Air Quality API (`https://air-quality-api.open-meteo.com/v1/air-quality`) — 20 global cities |
| `AI_TEXT_DETECTION_GENERAL` | 10 | 10 / 0 | `attested` | NIST AI RMF (`https://www.nist.gov/itl/ai-risk-management-framework`), NASA archival captions & Europe PMC pre-2018 primary text vs synthetic-style probes |
| `API_HEALTH_CHECK_GENERAL` | 11 | 11 / 0 | `attested`, `unverified` | Live REST/JSON payload & nullability checks (Blockscout, Google DoH, Open-Meteo, DefiLlama, USGS, NOAA, urlscan, GitHub, PyPI) |
| `ASSET_RESERVE_ATTESTATION_GENERAL` | 14 | 14 / 0 | `attested`, `unverified` | DefiLlama Stablecoins API (`https://stablecoins.llama.fi/stablecoins?includePrices=true`) with PoR limitation flags |
| `B2B_IDENTITY_ENRICHMENT_GENERAL` | 19 | 19 / 0 | `attested`, `unverified` | SEC EDGAR, ARES (CZ), Brønnøysund (NO), PRH YTJ (FI) firmographic enrichment records |
| `CARRIER_SERVICEABILITY_GENERAL` | 10 | 10 / 0 | `attested` | USPS DMM 101/123/601 (`https://pe.usps.com/text/dmm300/`) & eCFR `49 CFR 173.185` lithium battery limits |
| `CHATBOT_CONVERSATION_GENERAL` | 10 | 10 / 0 | `attested` | Multi-turn constraint retention, tone & empathy rubrics (NN/g ref `https://www.nngroup.com/articles/tone-voice-users/`) |
| `CHAT_COMPLETION_GENERAL` | 10 | 10 / 0 | `attested` | Foundational CS/HTTP/crypto/CAP/Big-O/IEEE-754 reasoning (RFC 9110 ref) |
| `CLOUD_RESOURCE_USAGE_GENERAL` | 20 | 20 / 0 | `attested` | Linux kernel, Kubernetes, PostgreSQL, Docker, AWS docs |
| `CODE_GENERATION_GENERAL` | 12 | 12 / 0 | `attested`, `unverified` | OWASP, Python hmac, Go Effective Go, RFC 4180, MDN, AWS backoff guidance |
| `CODE_PATCH_VERIFY_GENERAL` | 12 | 12 / 0 | `attested`, `unverified` | MITRE CWE, MDN, Node.js Crypto docs |
| `CODE_REVIEW_GENERAL` | 17 | 17 / 0 | `attested`, `unverified` | MITRE CWE, MDN, Node.js Crypto, Python docs |
| `COMMERCE_PURCHASE_VERIFY_GENERAL` | 11 | 11 / 0 | `attested` | Order/receipt/gateway reconciliation arithmetic & auth checks (PCI DSS ref) |
| `CONTENT_EXTRACTION_GENERAL` | 24 | 24 / 0 | `attested` | ClinicalTrials.gov API v2 & SEC EDGAR submissions JSON |
| `CONTENT_MODERATION_GENERAL` | 10 | 10 / 0 | `attested` | Phishing/seed-phrase/credential-leak/spam moderation vs benign debate controls (OWASP ref) |
| `CONTENT_VERIFICATION_GENERAL` | 17 | 17 / 0 | `attested` | IETF RFC 9110/3339/8446/3629/1912/9111, NIST FIPS 180-4, EIP-191, OSI MIT |
| `CONTRACT_OBLIGATION_AUDIT_GENERAL` | 20 | 20 / 0 | `attested` | Dated MSA/SOW/NDA/SLA/GDPR deadline & liability-cap audits (as of 2026-12-19) |
| `CORPORATE_REGISTRY_LOOKUP_GENERAL` | 40 | 40 / 0 | `attested` | GLEIF LEI API (incl. INACTIVE/RETIRED entities), Brønnøysund (NO), ARES (CZ), PRH YTJ (FI) |
| `CREDIT_SCORE_VERIFY_GENERAL` | 10 | 10 / 0 | `attested` | eCFR `12 CFR 1026.43` General QM/APOR/points-and-fees rules & DTI/utilization arithmetic |
| `CROSS_CHAIN_STATE_VERIFY_GENERAL` | 11 | 11 / 0 | `attested`, `unverified` | Public EVM JSON-RPC (`ethereum`, `arbitrum`, `base`, `polygon` via `publicnode.com`) block/state comparisons |
| `CRYPTO_PRICE_USD` | 17 | 17 / 0 | `unverified` | Truth sources (17): Binance, Binance.US, Bitfinex, Bitget, Bitstamp, Blockchain.info, Bybit, Coinbase v2, Coinbase Exchange, CoinGecko, CoinLore, Coinpaprika, Gate.io, Gemini, Kraken, KuCoin, MEXC |
| `CRYPTO_TRANSFER_VERIFY_GENERAL` | 11 | 11 / 0 | `attested`, `unverified` | Ethereum mainnet ETH-value transfer receipts via publicnode RPC (block 26666538) |
| `CRYPTO_YIELD_RATE_GENERAL` | 17 | 17 / 0 | `attested`, `unverified` | DefiLlama Yields API (`https://yields.llama.fi/pools`) — 15 major >$100M TVL pools |
| `CURRENCY_EXCHANGE_CONVERT` | 11 | 11 / 0 | `unverified` | Truth sources (7): FloatRates, Frankfurter v1, ExchangeRate-API Open, NBP Table A, Sveriges Riksbank SWEA, Norges Bank SDMX, CNB Daily Fixing |
| `CUSTOMER_TICKET_RESOLUTION_GENERAL` | 10 | 10 / 0 | `attested` | Support QA & policy compliance audits (incl. 2FA security & GDPR Art. 12) |
| `CVE_LOOKUP_CVSS` | 11 | 11 / 0 | `unverified` | Truth sources (8): CISA KEV, FIRST EPSS, NIST NVD 2.0, CIRCL CVE 5.1, OSV.dev, MITRE CVE AWG v5.1, GitHub Security Advisories REST, ENISA EUVD |
| `DATACENTER_TELEMETRY_VERIFY_GENERAL` | 10 | 10 / 0 | `attested` | ASHRAE Datacom thermal/PUE specification checks (`https://www.ashrae.org/technical-resources/bookstore/datacom-series`) |
| `DEEPFAKE_DETECTION_GENERAL` | 16 | 16 / 0 | `attested` | Official NASA Image & Video Library human-subject provenance checks (`https://images.nasa.gov/`, noting no pixel neural detector claimed) |
| `DELIVERY_WINDOW_VERIFY_GENERAL` | 10 | 10 / 0 | `attested` | Supplied-context dispatch slot, liftgate, dock hours, signature/PIN & SLA window checks (USPS DMM 123 ref) |
| `DNS_RECORD_LOOKUP_GENERAL` | 22 | 22 / 0 | `attested` | Google Public DNS over HTTPS (`https://dns.google/resolve`) — A, MX, NS, TXT, CAA |
| `DOCUMENT_AUTHENTICITY_GENERAL` | 11 | 11 / 0 | `attested`, `unverified` | Real SHA-256 digest matches/mismatches, expired cert & self-signed seal checks (NIST FIPS 180-4) |
| `EMAIL_SECURITY_GENERAL` | 13 | 13 / 0 | `attested`, `unverified` | Google DoH SPF (`v=spf1`) and `_dmarc` TXT policy records (incl. absent-DMARC edge case) |
| `EMBEDDING_GENERATION_GENERAL` | 20 | 20 / 0 | `attested` | Exact L2-normalized TF float vectors & cosine similarity (`numpy.linalg.norm`, `scikit-learn` feature extraction docs) |
| `ENTITY_EXTRACTION_GENERAL` | 17 | 17 / 0 | `attested` | PubChem PUG REST API (`https://pubchem.ncbi.nlm.nih.gov/`) incl. lookalike alcohols, isomers & industrial gases |
| `EVENT_OUTCOME_RESOLUTION_GENERAL` | 14 | 14 / 0 | `attested`, `unverified` | Live ESPN public scoreboard API (`https://site.api.espn.com/`) binary market resolutions across EPL, NHL, NFL, LaLiga & Bundesliga |
| `FACT_CHECK_GENERAL` | 30 | 30 / 0 | `attested`, `unverified` | OpenFDA Drug Label API (LASA pairs, boxed warnings, OTC vs Rx) & UniProtKB reviewed human entries |
| `FARE_RULE_VERIFY_GENERAL` | 10 | 10 / 0 | `attested` | US DOT 14 CFR 259.5, DOT Refund Rules, EU261, Montreal Convention |
| `FINANCIAL_DATA_GENERAL` | 22 | 22 / 0 | `attested`, `unverified` | SEC EDGAR XBRL CompanyFacts API (`https://data.sec.gov/api/xbrl/companyfacts/`) with stale-tag flags; US Treasury Fiscal Data average interest rates (`https://api.fiscaldata.treasury.gov/`) |
| `FLIGHT_AVAILABILITY_GENERAL` | 10 | 10 / 0 | `attested` | Supplied-context verification, 14 CFR 259.5, timezone/arithmetic & honest-abstention cases (no live GDS/PNR fabricated) |
| `FRAUD_DETECTION_GENERAL` | 10 | 10 / 0 | `attested` | BEC typosquatting, lapsed LEI, ATO velocity, duplicate invoice & card-testing risk checks (FBI/IC3 ref) |
| `FRAUD_RISK_GENERAL` | 10 | 10 / 0 | `attested` | Forward-looking signup/session/ATO risk scoring (NIST CSF ref `https://www.nist.gov/cyberframework`) |
| `FX_NOW_CAD` | 12 | 12 / 0 | `unverified` | Truth sources (8): Bank of Canada Valet, ECB SDMX EXR, FloatRates, Frankfurter v1, ExchangeRate-API Open, NBP Table A, Norges Bank SDMX, CNB Daily Fixing |
| `FX_NOW_EUR` | 11 | 11 / 0 | `unverified` | Truth sources (7): ECB SDMX EXR, FloatRates, Frankfurter v1, ExchangeRate-API Open, NBP Table A, Norges Bank SDMX, CNB Daily Fixing |
| `FX_NOW_SEK` | 12 | 12 / 0 | `unverified` | Truth sources (8): ECB SDMX EXR, FloatRates, Frankfurter v1, ExchangeRate-API Open, NBP Table A, Sveriges Riksbank SWEA, Norges Bank SDMX, CNB Daily Fixing |
| `GAME_RESULT_GENERAL` | 17 | 17 / 0 | `attested`, `unverified` | Live ESPN public scoreboard API (`https://site.api.espn.com/`) completed EPL, NHL, NFL, LaLiga & Bundesliga finals |
| `GAS_PRICE_GENERAL` | 12 | 12 / 0 | `attested` | Blockscout ETH v2 stats, publicnode EVM RPC `eth_gasPrice` (Ethereum, Arbitrum, Base, Optimism, Polygon, BSC, Avalanche) & mempool.space BTC fees |
| `GRAMMAR_SPELL_CHECK_GENERAL` | 10 | 10 / 0 | `attested` | 0-based offset verified spelling/homophone/agreement error detection (Merriam-Webster ref) |
| `GRID_POWER_PRICE_GENERAL` | 12 | 12 / 0 | `attested` | aWATTar DE/AT & Energy-Charts day-ahead grid power price APIs (`api.awattar.de`, `api.awattar.at`, `api.energy-charts.info`) |
| `HOTEL_AVAILABILITY_GENERAL` | 10 | 10 / 0 | `attested` | Supplied-context verification, cancellation/tax arithmetic & honest-abstention cases (no live PMS/GDS fabricated) |
| `IMAGE_CAPTIONING_GENERAL` | 10 | 10 / 0 | `attested` | Official NASA Image Library catalog subjects framed as W3C WAI concise alt-text captions (`https://images.nasa.gov/`) |
| `IMAGE_VERIFICATION_GENERAL` | 17 | 17 / 0 | `attested`, `unverified` | Official NASA JPEG header & EXIF/XMP/SHA-256 integrity checks (`https://images.nasa.gov/`, re-encoding caveats noted) |
| `INVOICE_LEDGER_RECONCILE_GENERAL` | 12 | 12 / 0 | `attested` | 3-way match PO/GRN/invoice reconciliation arithmetic (qty, price, VAT, freight, FX, dupes, credit notes) |
| `IP_GEOLOCATION_GENERAL` | 13 | 13 / 0 | `attested`, `unverified` | ipwho.is geolocation/ASN lookup for 10 public infrastructure IPs with anycast caveats |
| `KEYWORD_EXTRACTION_GENERAL` | 10 | 10 / 0 | `attested` | Topical keyphrases extracted from live GHSA 2026 advisories, OpenFDA recall, ECB & SEC releases |
| `KYC_BIOMETRIC_LIVENESS_GENERAL` | 10 | 10 / 0 | `attested` | NIST SP 800-63A/B supplied-context compliance & honest-abstention cases (no raw biometrics fabricated) |
| `LANGUAGE_GENERATION_GENERAL` | 16 | 16 / 0 | `attested` | MDN, RFC 9110, OpenFDA, Conventional Commits, GLEIF, CISA, curl, OSI |
| `LANGUAGE_TRANSLATION_GENERAL` | 13 | 13 / 0 | `attested`, `unverified` | Official PRH YTJ FI/SV/EN trilingual NACE industry descriptions |
| `LIQUIDITY_DEPTH_VERIFY_GENERAL` | 20 | 20 / 0 | `attested` | Live orderbook depth snapshots from Binance, Coinbase Exchange & Kraken public REST APIs |
| `LIVE_PORT_CONGESTION_GENERAL` | 10 | 10 / 0 | `attested` | Finnish Digitraffic live AIS vessel counts (`navStat` anchored vs moored vs underway, `https://www.digitraffic.fi/en/marine-traffic/`) |
| `LIVE_SHELF_PRICE_GENERAL` | 12 | 12 / 0 | `attested` | Steam Store API (`store.steampowered.com`) & public Shopify `products.json` feeds (`allbirds`, `keychron`, `glossier`, `kith`) |
| `LLM_OUTPUT_EVALUATION_GENERAL` | 10 | 10 / 0 | `attested` | Reference-grounded hallucination & unit-error evaluation checks (MT-Bench ref) |
| `LOAN_INTEREST_RATE_QUOTE_GENERAL` | 11 | 11 / 0 | `attested`, `unverified` | Freddie Mac PMMS CSV (`freddiemac.com/pmms`), Bank of Canada Prime (`V80691311`), NY Fed SOFR/EFFR & US Treasury Fiscal Data |
| `MACRO_ECONOMIC_INDICATOR_GENERAL` | 20 | 20 / 0 | `attested` | ECB Data API (MRR, DFR, HICP), US BLS Public API v1 (CPI-U, UNRATE, Payrolls), Eurostat API |
| `MALWARE_DETECTION_HASH` | 11 | 11 / 0 | `unverified` | Truth sources (3): CIRCL Hashlookup NSRL/RDS API (SHA-256, MD5, SHA-1) |
| `MEDIA_AUTHENTICITY_CHECK_GENERAL` | 17 | 17 / 0 | `attested`, `unverified` | Official NASA catalog real photos vs artist concept illustrations vs IR science composites (`https://images.nasa.gov/`) |
| `MEDIA_FORENSIC_VERIFY_GENERAL` | 10 | 10 / 0 | `attested` | Direct binary JPEG segment/SOF/DQT/APP0-2/EXIF/XMP/SHA-256 header audits on NASA CDN assets (`https://images.nasa.gov/`) |
| `MINING_HASHPRICE_VERIFY_GENERAL` | 13 | 13 / 0 | `attested`, `unverified` | mempool.space Bitcoin mining/difficulty/mempool API (`https://mempool.space/`) |
| `NEWS_HEADLINES_GENERAL` | 11 | 11 / 0 | `attested`, `unverified` | ECB Press RSS, SEC Press Releases RSS, Hacker News Algolia API, OpenFDA Enforcement (dated lists) |
| `NEWS_SEARCH_GENERAL` | 11 | 11 / 0 | `attested`, `unverified` | SEC Press Releases RSS & ECB Press RSS coverage lookup with canonical links |
| `ONCHAIN_METRIC_VERIFY_GENERAL` | 13 | 13 / 0 | `attested` | Block-pinned `eth_getBalance` & `eth_getTransactionCount` via publicnode RPC (Ethereum, Arbitrum, Polygon) |
| `ONCHAIN_TX_LOOKUP_GENERAL` | 20 | 20 / 0 | `attested` | Ethereum mainnet contract-call tx receipts via publicnode RPC (block 26666538) |
| `OPTIMAL_EXECUTION_ROUTE_GENERAL` | 12 | 12 / 0 | `attested`, `unverified` | Kraken, Coinbase Exchange & Binance public orderbook execution VWAP & slippage routing snapshots (buy & sell) |
| `PACKAGE_STATUS_GENERAL` | 10 | 10 / 0 | `attested` | UPU S10 / USPS DMM supplied-context tracking checks & honest-abstention cases (no live carrier API fabricated) |
| `PAYMENT_METHOD_VERIFY_GENERAL` | 11 | 11 / 0 | `attested`, `unverified` | Verified Luhn (mod-10) & ISO 13616 IBAN (mod-97) checksums with live-auth caveats |
| `PLAGIARISM_DETECTION_GENERAL` | 10 | 10 / 0 | `attested` | Verbatim copy, uncredited paraphrase, properly cited quote & unrelated controls |
| `PORT_SCAN_AUDIT_GENERAL` | 17 | 17 / 0 | `attested`, `unverified` | Shodan InternetDB passive open-port/hostname/tag/CVE lookups (`https://internetdb.shodan.io/`) on public DNS/CDN infrastructure |
| `PRODUCT_AUTHENTICITY_GENERAL` | 11 | 11 / 0 | `attested`, `unverified` | GS1 GTIN/EAN check-digit validation & counterfeit-indicator checks (`https://www.gs1.org/`) |
| `PURCHASE_ORDER_VERIFY_GENERAL` | 20 | 20 / 0 | `attested` | ERP PO approval threshold, budget, vendor mismatch & cancellation checks |
| `QUESTION_ANSWERING_GENERAL` | 33 | 33 / 0 | `attested`, `unverified` | USGS Earthquake Catalog GeoJSON events (15) + npm/PyPI package registry metadata (15) |
| `REGRESSION_VERIFY_GENERAL` | 12 | 12 / 0 | `attested`, `unverified` | Build/API regression gate verdicts (functional break, auth bypass, skipped security check, clean pass) |
| `REGULATORY_FILING_MONITOR_GENERAL` | 21 | 21 / 0 | `attested` | SEC EDGAR Submissions API (`https://data.sec.gov/submissions/`) |
| `RESEARCH_QUERY_GENERAL` | 27 | 27 / 0 | `attested`, `unverified` | ClinicalTrials.gov API v2 (`https://clinicaltrials.gov/api/v2/`) active/completed & TERMINATED/WITHDRAWN studies with `whyStopped` reasons |
| `RESEARCH_SYNTHESIS_GENERAL` | 16 | 16 / 0 | `attested`, `unverified` | OpenAlex, Europe PMC (`ebi.ac.uk/europepmc`) & ClinicalTrials.gov v2 multi-record citation/status/enrollment syntheses |
| `RETURN_POLICY_VERIFY_GENERAL` | 11 | 11 / 0 | `attested` | EU 14-day withdrawal/Art. 16 exemptions, EU 2-year legal guarantee & US restocking-fee arithmetic |
| `ROUTE_ETA_GENERAL` | 12 | 12 / 0 | `attested` | OSRM road-graph driving baselines (`project-osrm.org`, 8 routes) & live TfL London Journey Planner (`api.tfl.gov.uk`, 4 routes) |
| `SANCTIONS_SCREENING_MATCH_GENERAL` | 18 | 18 / 0 | `attested`, `unverified` | OFAC SDN official XML list (`sanctionslistservice.ofac.treas.gov`) exact hits vs false-positive/clean screening cases |
| `SATELLITE_IMAGERY_ANALYSIS_GENERAL` | 11 | 11 / 0 | `attested`, `unverified` | Element84 Earth Search Sentinel-2 L2A STAC (`earth-search.aws.element84.com/v1/search`) cloud/vegetation/water/snow breakdown across 10 AOIs |
| `SECURITY_REVIEW_GENERAL` | 31 | 31 / 0 | `attested`, `unverified` | GitHub Security Advisories API (`https://api.github.com/advisories`) — 30 2026 critical/high advisories |
| `SEMANTIC_SIMILARITY_GENERAL` | 20 | 20 / 0 | `attested` | GLEIF, MDN, RFC 9111, NVD, ECB, PubChem, POSIX docs |
| `SENSOR_TELEMETRY_VERIFY_GENERAL` | 16 | 16 / 0 | `attested`, `unverified` | Supplied sensor calibration/drift/anomaly checks (NIST ref) + live USGS seismic & NOAA SWPC planetary Kp telemetry |
| `SENTIMENT_ANALYSIS_GENERAL` | 10 | 10 / 0 | `attested` | Positive, negative, neutral & mixed sentiment evaluations on operational/support texts |
| `SERVER_UPTIME_MONITOR_GENERAL` | 11 | 11 / 0 | `attested`, `unverified` | Live HTTPS uptime/connect/TLS/total latency probes across 10 public APIs (2026-12-19) |
| `SHIPMENT_DELAY_RISK_GENERAL` | 11 | 11 / 0 | `attested`, `unverified` | Forward-looking delay risk grounded in live FAA NAS Status XML (`nasstatus.faa.gov`), Digitraffic AIS queues & Open-Meteo weather |
| `SHIP_RATE_ETA_GENERAL` | 11 | 11 / 0 | `attested` | USPS Notice 123 retail tables (eff. Oct 4, 2026) & USPS Priority Mail / Express / Ground Advantage transit standards |
| `SKU_IN_STOCK_GENERAL` | 14 | 14 / 0 | `attested`, `unverified` | Live Shopify `products.json` `available` flags (`allbirds`, `keychron`, mix of in-stock & out-of-stock SKUs; unit counts not disclosed) |
| `SLA_COMPLIANCE_GENERAL` | 20 | 20 / 0 | `attested` | Google SRE SLO handbook arithmetic audits (uptime budgets & P1 resolution SLAs) |
| `SMART_CONTRACT_AUDIT_GENERAL` | 11 | 11 / 0 | `attested`, `unverified` | Blind Solidity security audits (SWC-104/105/107/112/113/115/128, replay, rounding, clean CEI control) |
| `SOCIAL_BOT_DETECTION_GENERAL` | 11 | 11 / 0 | `attested`, `unverified` | Bluesky public profile & feed cadence snapshots (`public.api.bsky.app`, self-declared bot vs CMS syndication vs editorial) |
| `SPEECH_TO_TEXT_GENERAL` | 10 | 10 / 0 | `attested` | W3C WebVTT / RFC 6716 / RFC 3550 transcript/timing checks & honest-abstention cases (no raw audio fabricated) |
| `SPORTS_SCORE_GENERAL` | 11 | 11 / 0 | `attested`, `unverified` | Live ESPN public scoreboard API (`https://site.api.espn.com/`) live & final box scores (NBA, LaLiga, Bundesliga) |
| `SSL_VERIFICATION_CERT` | 12 | 12 / 0 | `unverified` | Truth sources (3): Qualys SSL Labs v3 (cached), SSLMate Cert Spotter CT API, Google Public DoH (CAA) |
| `STOCK_PRICE_US_EQUITY` | 10 | 10 / 0 | `unverified` | Truth sources (incl. TS14): Yahoo Finance v8 (`query1`/`query2`), StockAnalysis (`stockanalysis.com`, `api.stockanalysis.com`), and additional public no-key equity descriptors in `truth_sources/` |
| `STORM_ALERT_GENERAL` | 19 | 19 / 0 | `attested`, `unverified` | US National Weather Service active alerts (`https://api.weather.gov/alerts/active`) — 18 bulletins |
| `TASK_COMPLETION_GENERAL` | 10 | 10 / 0 | `attested` | End-to-end multi-step execution workflows (AP 3-way match, YAML migration, DB rollout, CVE triage, key rotation) |
| `TASK_EXECUTION_QUALITY_GENERAL` | 14 | 14 / 0 | `attested`, `unverified` | JSON Schema, strict ordering, formatting, null-preservation & arithmetic rubric grading |
| `TELEGRAPH_KNOWLEDGE_GENERAL` | 11 | 11 / 0 | `attested`, `unverified` | Official `telegraph-docs` eval-pool rules (`min_submitters`, limits, signing, median truth sources, epoch freeze) |
| `TEXT_AUTHENTICITY_CHECK_GENERAL` | 16 | 16 / 0 | `attested` | SEC EDGAR/ECB press releases, OpenFDA recalls, NASA captions, RFC 9110 quotes & paraphrase-vs-verbatim checks |
| `TEXT_CLASSIFICATION_GENERAL` | 15 | 15 / 0 | `attested` | OpenFDA Drug Enforcement recalls classified into Class I / II / Not Yet Classified |
| `TEXT_GENERATION_GENERAL` | 16 | 16 / 0 | `attested` | GLEIF, MITRE CWE, Anjoman docs, Kubernetes, Python, Linux kernel, Europe PMC |
| `TEXT_SUMMARIZATION_GENERAL` | 12 | 12 / 0 | `attested` | OpenFDA prescribing labels (6) & ClinicalTrials.gov records (6) embedded excerpts |
| `TEXT_TO_SPEECH_GENERAL` | 10 | 10 / 0 | `attested` | W3C SSML 1.1 / PLS 1.0 prosody/markup checks & honest-abstention cases (no raw audio fabricated) |
| `THREAT_INTELLIGENCE_INDICATOR` | 16 | 16 / 0 | `unverified` | Truth sources (9): CISA KEV, abuse.ch Feodo (recommended & full), Shodan InternetDB, SANS ISC/DShield, StopForumSpam, Spamhaus DROP v4, Ransomware.live v2, AlienVault OTX IPv4 |
| `THREAT_IP_REPUTATION_GENERAL` | 11 | 11 / 0 | `attested`, `unverified` | abuse.ch Feodo Tracker recommended & full historical botnet C2 JSON feeds (positive C2 hits + public DNS clean controls) |
| `TOKEN_HOLDER_COUNT_GENERAL` | 12 | 12 / 0 | `attested`, `unverified` | Ethereum Blockscout API (`eth.blockscout.com`) ERC-20 holder counts |
| `TOKEN_TOTAL_SUPPLY_VERIFY_GENERAL` | 20 | 20 / 0 | `attested` | Ethereum ERC-20 `totalSupply()` (`0x18160ddd`) at block 26666538 for 10 major tokens |
| `TRANSACTION_RISK_GENERAL` | 11 | 11 / 0 | `attested`, `unverified` | Payment authorization & chargeback risk scoring (EMV, 3DS, AVS/CVV, velocity, VPN) |
| `TRAVEL_DISRUPTION_GENERAL` | 13 | 13 / 0 | `attested` | Live FAA NAS Status XML (`https://nasstatus.faa.gov/`) ground stops, GDPs & volume delay programs |
| `TRAVEL_TRANSIT_LOCK_GENERAL` | 10 | 10 / 0 | `attested` | Supplied-context transit schedule/timezone/buffer checks & honest-abstention cases |
| `TVL_LOOKUP_GENERAL` | 15 | 15 / 0 | `attested` | DefiLlama Protocols API (`https://api.llama.fi/protocols`) — top 15 protocols/venues |
| `TWITTER_SEARCH_GENERAL` | 10 | 10 / 0 | `attested` | W3C ActivityStreams / RFC 3339 supplied-context verification & honest-abstention cases (no live X API fabricated) |
| `URL_SAFE_GENERAL` | 11 | 11 / 0 | `attested`, `unverified` | urlscan.io search metadata (`https://urlscan.io/api/v1/search/`) with blocklist-limitation caveats |
| `URL_SCAN_VERDICT` | 10 | 10 / 0 | `unverified` | Truth sources (3): urlscan.io Public Search API, Sinking Yachts Phishing Check, OpenPhish Community Feed |
| `VALIDATOR_PERFORMANCE_VERIFY_GENERAL` | 12 | 12 / 0 | `attested` | Ethereum Beacon API (`ethereum-beacon-api.publicnode.com`) & Solana mainnet `getVoteAccounts` RPC (`api.mainnet-beta.solana.com`) |
| `VENDOR_VERIFY_GENERAL` | 28 | 28 / 0 | `attested`, `unverified` | GLEIF LEI API (ambiguous same-name multi-jurisdiction, lapsed & retired traps) & SEC EDGAR CIK/EIN verification |
| `VESSEL_TELEMETRY_VERIFY_GENERAL` | 14 | 14 / 0 | `attested`, `unverified` | Finnish Digitraffic live AIS positions, SOG/COG/heading, draught & destination (`https://www.digitraffic.fi/en/marine-traffic/`) |
| `VIDEO_VERIFICATION_GENERAL` | 17 | 17 / 0 | `attested`, `unverified` | Official NASA Image & Video Library HTTPS MP4 archival origin checks (`https://images.nasa.gov/`, frame-decode limits noted) |
| `VULNERABILITY_TRIAGE_GENERAL` | 20 | 20 / 0 | `attested`, `unverified` | CISA KEV Catalog + FIRST EPSS + NIST NVD |
| `WALLET_BALANCE_CHECK_GENERAL` | 20 | 20 / 0 | `attested` | Multi-chain EVM `eth_getBalance` RPC checks (`ethereum`, `base`, `optimism` via `publicnode.com`) |
| `WAREHOUSE_INVENTORY_GENERAL` | 11 | 11 / 0 | `attested` | Fulfilment ATP, days-of-cover, reorder point, reserve/backorder & cold-room expiry arithmetic |
| `WASH_TRADING_DETECTION_GENERAL` | 11 | 11 / 0 | `attested`, `unverified` | Closed-loop circular transfer & self-trade heuristics (SEC Enforcement ref `https://www.sec.gov/about/divisions-offices/division-enforcement`) |
| `WEATHER_CHECK_TEMPERATURE` | 13 | 13 / 0 | `unverified` | Truth sources (6): MET Norway, Bright Sky (DWD), wttr.in, Open-Meteo, NWS station observations, 7Timer! Civil |
| `WEATHER_FORECAST_GENERAL` | 15 | 15 / 0 | `attested`, `unverified` | Open-Meteo 48-hour daily forecast API (`https://api.open-meteo.com/v1/forecast`) — 14 cities |
| `WEATHER_FORECAST_VERIFY_GENERAL` | 12 | 12 / 0 | `attested` | Open-Meteo observed past-day verification (12 cities: close hits vs busted forecasts) |
| `WEB_SEARCH_GENERAL` | 13 | 13 / 0 | `attested`, `unverified` | Live GitHub REST API top-starred active repository snapshots (2026-12-19) |

## Stuck 2/3 Pools Activated in Epoch 229 (7 pools)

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

## Additional 2/3 Pools Activated in Epoch 230 (4 pools)

During Phase 6, four additional stuck `2/3` media-verification intents received grounded NASA Image & Video Library provenance rows (`http 200` verified HTTPS URLs + binary JPEG header forensics) and transitioned on Epoch 229 → 230 rollover to **`active_epoch: 230` with `active_submitters: 3`**:

| Intent | Prior Snapshot (2/3, Ep 219) | New Rows Added | Active Ep 230 Total |
|---|---:|---:|---:|
| `VIDEO_VERIFICATION_GENERAL` | 13 | 6 | **19** (`3 / 3`, Ep 230) |
| `IMAGE_VERIFICATION_GENERAL` | 15 | 6 | **21** (`3 / 3`, Ep 230) |
| `MEDIA_AUTHENTICITY_CHECK_GENERAL` | 15 | 7 | **22** (`3 / 3`, Ep 230) |
| `DEEPFAKE_DETECTION_GENERAL` | 15 | 6 | **21** (`3 / 3`, Ep 230) |

## Deterministic & Hybrid Truth Sources Active in Epoch 232 (12 required intents + 9 unlocked quorums)

All 12 deterministic/hybrid canonical intents include our admitted no-key HTTPS `truth_source` descriptors inside their active Epoch 229 snapshots (`CRYPTO_PRICE_USD`: 39 sources / 12 submitters, `CURRENCY_EXCHANGE_CONVERT`: 15/9, `FX_NOW_CAD`: 24/13, `FX_NOW_EUR`: 28/19, `FX_NOW_SEK`: 22/12, `SSL_VERIFICATION_CERT`: 7/6, `STOCK_PRICE_US_EQUITY`: 7/5, `WEATHER_CHECK_TEMPERATURE`: 21/12, `CVE_LOOKUP_CVSS`: 25/12, `MALWARE_DETECTION_HASH`: 7/5, `THREAT_INTELLIGENCE_INDICATOR`: 10/5, `URL_SCAN_VERDICT`: 6/5). Wave 5 added **12 more** validated no-key HTTPS descriptors (`admitted`, queued for Epoch 231) across `SSL_VERIFICATION_CERT` (+2), `URL_SCAN_VERDICT` (+2), `MALWARE_DETECTION_HASH` (+2), and `THREAT_INTELLIGENCE_INDICATOR` (+6). Wave 6 added **7 more** unique no-key descriptors (14 intent-rows, `admitted`, queued for Epoch 231) across `FX_NOW_EUR` (+2), `FX_NOW_CAD` (+2), `FX_NOW_SEK` (+3), `CURRENCY_EXCHANGE_CONVERT` (+3), `CVE_LOOKUP_CVSS` (+3), and `WEATHER_CHECK_TEMPERATURE` (+1). Wave 7 (`TS7`, `2026-12-20T04:45:54Z`, **37 new** unique validated no-key plain-GET HTTPS descriptors, 0 rejections) strengthened all 6 thin required-truth-source intents (`STOCK_PRICE_US_EQUITY`: +3 via Robinhood/Zacks/TradingView; `SSL_VERIFICATION_CERT`: +2 via NetworkCalc/AdGuard DoH CAA; `URL_SCAN_VERDICT`: +3 via PhishStats/Pulsedive/Phish Report; `MALWARE_DETECTION_HASH`: +3 via FileScan.io/Team Cymru MHR MD5 & SHA-1; `THREAT_INTELLIGENCE_INDICATOR`: +1 via Fraunhofer FKIE Malpedia; `WEATHER_CHECK_TEMPERATURE`: +5 via NOAA METAR/SMHI/HKO/Singapore NEA/Australia BoM) and **unlocked 9 additional 2/3 truth-source quorums to 3/3 active in Epoch 231** (`miss=0`, `pend=0`): `ASSET_RESERVE_ATTESTATION_GENERAL`, `CRYPTO_YIELD_RATE_GENERAL`, `FINANCIAL_DATA_GENERAL`, `GAME_RESULT_GENERAL`, `IP_GEOLOCATION_GENERAL`, `MINING_HASHPRICE_VERIFY_GENERAL` (4 total), `SANCTIONS_SCREENING_MATCH_GENERAL`, `TOKEN_HOLDER_COUNT_GENERAL` (4 total), and `VULNERABILITY_TRIAGE_GENERAL`. Wave 8 (`TS8`, **18 new** unique no-key plain-GET descriptors, `admitted`, **active in Epoch 232**) advanced 18 of 19 remaining `1/3` truth-source intents to `2/3` (`miss=1`). Wave 9 (`TS9`, **15 new** unique plain-GET HTTP-200 verified no-key descriptors / **27 intent-rows**, `admitted`, 0 rejections, 0 duplicates) reinforced the 8 thinnest required truth-source intents: `STOCK_PRICE_US_EQUITY` (+2: Webull, Seeking Alpha), `SSL_VERIFICATION_CERT` (+3: AliDNS DoH CAA/TLSA, Google DoH TLSA), `MALWARE_DETECTION_HASH` (+3: AlienVault OTX File Hash, Team Cymru MHR MD5/SHA-1 via AdGuard DoH), `URL_SCAN_VERDICT` (+3: Google Safe Browsing Transparency Report, AlienVault OTX Domain & URL), and multi-intent FX (+4×4=16 across `FX_NOW_EUR`, `FX_NOW_CAD`, `FX_NOW_SEK`, `CURRENCY_EXCHANGE_CONVERT`: Coinbase v2 Exchange Rates, Reserve Bank of Australia F11 CSV, Danmarks Nationalbank FX XML, US Treasury Fiscal Data). Wave 10 (`TS10`, **11 new** unique plain-GET HTTP-200 verified no-key descriptors, `admitted`, 0 rejections, 0 duplicates) strengthened `CVE_LOOKUP_CVSS` (+3: Red Hat Security Data, Canonical Ubuntu Security, Microsoft MSRC CVRF v3.0), `THREAT_INTELLIGENCE_INDICATOR` (+6: CISA Advisories RSS, CERT-EU RSS, Blocklist.de, Emerging Threats, CINS Score, GreenSnow), and `WEATHER_CHECK_TEMPERATURE` (+2: ECCC Canada Realtime OGC API, Japan Meteorological Agency).

## Phase 14 — Completing 136 / 136 Canonical Intents (Honest Supplied-Context & Abstention Cases)

The 8 canonical intents that depend on private GDS/PNR/carrier APIs, authenticated X/Twitter search, or raw biometric/audio fixtures are now covered with **10 individually crafted, non-templated `preference_pair` rows each** (80/80 accepted, 0 duplicates, 0 rejections, max trigram Jaccard `0.056`, all `source_url`s verified HTTP 200). **No live private data, biometrics, or audio waveforms are fabricated** — every row tests supplied-context verification, timezone/arithmetic reconciliation, standards compliance (14 CFR 259.5, 16 CFR, NIST SP 800-63A/B, UPU S10, USPS DMM, W3C SSML 1.1/PLS 1.0/WebVTT/ActivityStreams, RFC 3339/6716/3550), or honest abstention when required live feeds/media are absent:

| Canonical Intent | Added (Phase 14) | Live Submitters | Pool Status |
|---|---:|---:|---|
| `FLIGHT_AVAILABILITY_GENERAL` | 10 (`eligible`) | **3** (was 2) | **Unlocked 2/3 → 3/3** (LIVE `esub=3`) |
| `HOTEL_AVAILABILITY_GENERAL` | 10 (`eligible`) | **3** (was 2) | **Unlocked 2/3 → 3/3** (LIVE `esub=3`) |
| `KYC_BIOMETRIC_LIVENESS_GENERAL` | 10 (`eligible`) | **3** (was 2) | **Unlocked 2/3 → 3/3** (LIVE `esub=3`) |
| `PACKAGE_STATUS_GENERAL` | 10 (`eligible`) | 6 (was 5) | LIVE in Epoch 234 |
| `SPEECH_TO_TEXT_GENERAL` | 10 (`eligible`) | **3** (was 2) | **Unlocked 2/3 → 3/3** (LIVE `esub=3`) |
| `TEXT_TO_SPEECH_GENERAL` | 10 (`eligible`) | **3** (was 2) | **Unlocked 2/3 → 3/3** (LIVE `esub=3`) |
| `TRAVEL_TRANSIT_LOCK_GENERAL` | 10 (`eligible`) | 4 (was 3) | LIVE in Epoch 234 |
| `TWITTER_SEARCH_GENERAL` | 10 (`eligible`) | 4 (was 3) | LIVE in Epoch 234 |

## Phase 15 + TS14 — Bringing All 136 / 136 Canonical Intents to ≥10 Rows (`102` rows now `eligible`)

Phase 15 added **100 `attested` preference pairs** (+10 each across `CLOUD_RESOURCE_USAGE_GENERAL`, `CONTRACT_OBLIGATION_AUDIT_GENERAL`, `EMBEDDING_GENERATION_GENERAL`, `LIQUIDITY_DEPTH_VERIFY_GENERAL`, `ONCHAIN_TX_LOOKUP_GENERAL`, `PURCHASE_ORDER_VERIFY_GENERAL`, `SEMANTIC_SIMILARITY_GENERAL`, `SLA_COMPLIANCE_GENERAL`, `TOKEN_TOTAL_SUPPLY_VERIFY_GENERAL`, and `WALLET_BALANCE_CHECK_GENERAL`), and TS14 added **2 live no-key HTTPS `truth_source` descriptors** (`stock_stockanalysis_quote.yaml`, `stock_stockanalysis_api_mirror.yaml`) for `STOCK_PRICE_US_EQUITY`. Total live snapshot: **1,952 `eligible` + 0 `admitted` = 1,952** (`1,919` unique `row_hash`es, **136 / 136** intents with **`min=10, max=40`**).

## Excluded / Rejected Rows Disclosure

- **52 early Phase 1 `near_duplicate` rejections** occurred during the initial upload batches (`2026-12-19T16:59Z`–`17:13Z`) before prompt-template diversification.
- **4 `source_url_rejected` truth-source rows** came from a single mutable CDN descriptor (`fx_fawaz_cdn.yaml` using `@latest`), excluded from this repository.
- **1,187 consecutive accepted rows (0 rejections, 0 duplicates)** spanned Phase 2, truth-source waves 3–7, Phases 3–8 (`2026-12-19T17:13:39Z`–`2026-12-20T00:36Z`).
- **8 Phase 9 `near_duplicate` rejections** occurred at `2026-12-20T00:43Z` on three templated NASA media prompts (`IMAGE_CAPTIONING_GENERAL`: 3, `IMAGE_VERIFICATION_GENERAL`: 2, `MEDIA_FORENSIC_VERIFY_GENERAL`: 3); **51 / 59** Phase 9 rows were admitted (total rejected across all batches: **64** = 60 `near_duplicate` + 4 `source_url_rejected`).
