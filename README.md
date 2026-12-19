# Telegraph Season II · Part 2 — Evaluation Pool Material (Track 03)

Independently curated and live-API-verified **Evaluation Pool Material** submitted by `driftwork-dev` (`0x2f3d6ee848dc5db584e880d448c5967e46d8df8d`) for the [Telegraph Hackathon — Season II · Part 2](https://anjoman.ai/dashboard/hackathon/season-2/part-2) (**Track 03: Evaluation Pool Material**).

- **License:** Apache-2.0
- **Network:** Ethereum Sepolia (`chain_id: 11155111`)
- **Missions Covered:**
  - **Mission 16 — Business & Commerce** (`telegraphprotocol/bounties#266`)
  - **Mission 17 — Healthcare & Life Sciences** (`telegraphprotocol/bounties#267`)
  - **Mission 18 — Science & Engineering** (`telegraphprotocol/bounties#268`)
- **Verified Live Total:** **749 admitted rows (735 unique `row_hash` values) across 65 canonical intents** (694 `attested` preference pairs with reference `truth` + 55 admitted public no-key `truth_source` rows across 12 deterministic/hybrid intents; multi-intent FX YAML descriptors are intentionally submitted once per intent).
- **Live Devnode Verification:**
  [`GET /api/evalpool/submissions/mine?submitter=0x2f3d6ee848dc5db584e880d448c5967e46d8df8d`](https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0x2f3d6ee848dc5db584e880d448c5967e46d8df8d)

## What is in this repository

- `INVENTORY.md` — per-intent admitted row counts, provenance classes, primary source APIs, and the 7 stuck `2/3` pools unlocked by this contributor.
- `inventory/admitted_manifest.json` — machine-readable manifest of every admitted `row_hash` and `case_id` (zero raw evaluation prompts/answers published).
- `truth_sources/*.yaml` — 41 no-key public HTTPS `truth_source` descriptors (all passing local schema/SSRF validation and admitted on devnode).
- `scripts/validate_truth_sources.py` — zero-dependency schema and SSRF/security validator (with optional `--live-probe`).
- `tests/test_truth_sources.py` — unit & negative security tests.
- `evidence/mcp_evidence.md` — redacted Telegraph MCP v2.4.3 stdio outputs, Epoch 228 rankings, and live Mission 16 receipt evidence.

## Reproduce Checks

```bash
python3 scripts/validate_truth_sources.py
python3 -m unittest discover -s tests -v
```

## Privacy & Integrity

- No private keys, credentials, or raw evaluation prompts/answers/reference `truth` texts are published here.
- Every factual preference pair was grounded in live HTTPS/RPC responses retrieved on `2026-12-19` from official public APIs (GLEIF, Brønnøysund, ARES, PRH YTJ, SEC EDGAR Submissions & XBRL CompanyFacts, ClinicalTrials.gov v2, OpenFDA Labels & Drug Enforcement, Europe PMC, OpenAlex, PubChem, UniProt, CISA KEV, FIRST EPSS, NIST NVD, GitHub Security Advisories & REST API, abuse.ch Feodo Tracker, urlscan.io, Google DoH, Open-Meteo Weather/Forecast/Air Quality, US NWS Alerts, USGS Earthquakes, ECB Data API & Press RSS, SEC Press RSS, US BLS v1, Eurostat, DefiLlama Stablecoins, Blockscout ETH v2, Ethereum/Arbitrum/Polygon publicnode RPCs, Hacker News Algolia, npm/PyPI) and authoritative standards/audit references (MITRE CWE, SWC Registry, IETF RFCs, NIST FIPS 180-4, MDN, US DOT, EU261, EU CRD, Google SRE SLO handbook, IFRS, ASCM, GDPR).
- Phase 2 (264 rows), truth-source waves 3 & 4 (26 rows), and Phase 3 (163 rows) all passed devnode ingestion with **0 rejections and 0 duplicates**.
- All 4 rejected `source_url_rejected` truth-source rows were from a single mutable CDN descriptor (`fx_fawaz_cdn.yaml` using `@latest`), which is excluded from this repository.
