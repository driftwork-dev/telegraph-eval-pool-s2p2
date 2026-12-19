# Telegraph Season II · Part 2 — Evaluation Pool Material (Track 03)

Independently curated and live-API-verified **Evaluation Pool Material** submitted by `driftwork-dev` (`0x2f3d6ee848dc5db584e880d448c5967e46d8df8d`) for the [Telegraph Hackathon — Season II · Part 2](https://anjoman.ai/dashboard/hackathon/season-2/part-2) (**Track 03: Evaluation Pool Material**).

- **License:** Apache-2.0
- **Network:** Ethereum Sepolia (`chain_id: 11155111`)
- **Missions Covered:**
  - **Mission 16 — Business & Commerce** (`telegraphprotocol/bounties#266`)
  - **Mission 17 — Healthcare & Life Sciences** (`telegraphprotocol/bounties#267`)
  - **Mission 18 — Science & Engineering** (`telegraphprotocol/bounties#268`)
- **Verified Live Total:** **575 admitted rows (564 unique `row_hash` values) across 49 canonical intents** (531 `attested` preference pairs with reference `truth` + 44 admitted public no-key `truth_source` rows across 12 deterministic/hybrid intents; multi-intent FX YAML descriptors are intentionally submitted once per intent).
- **Live Devnode Verification:**
  [`GET /api/evalpool/submissions/mine?submitter=0x2f3d6ee848dc5db584e880d448c5967e46d8df8d`](https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0x2f3d6ee848dc5db584e880d448c5967e46d8df8d)

## What is in this repository

- `INVENTORY.md` — per-intent admitted row counts, provenance classes, primary source APIs, and the 7 stuck `2/3` pools unlocked by this contributor.
- `inventory/admitted_manifest.json` — machine-readable manifest of every admitted `row_hash` and `case_id` (zero raw evaluation prompts/answers published).
- `truth_sources/*.yaml` — 33 no-key public HTTPS `truth_source` descriptors (all passing local schema/SSRF validation and admitted on devnode).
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
- Every factual preference pair was grounded in live HTTPS/RPC responses retrieved on `2026-12-19` from official public APIs (GLEIF, Brønnøysund, ARES, PRH, SEC EDGAR Submissions & XBRL CompanyFacts, ClinicalTrials.gov v2, OpenFDA, Europe PMC, OpenAlex, PubChem, UniProt, CISA KEV, FIRST EPSS, NIST NVD, GitHub Security Advisories, abuse.ch Feodo Tracker, urlscan.io, Google DoH, Open-Meteo Weather/Forecast/Air Quality, US NWS Alerts, USGS Earthquakes, ECB Data API, US BLS v1, Eurostat, DefiLlama Stablecoins, Blockscout ETH v2, Ethereum/Arbitrum/Polygon publicnode RPCs, npm/PyPI) and authoritative standards documentation (MITRE CWE, IETF RFCs, MDN, US DOT, EU261, Google SRE SLO handbook).
- Phase 2 added 264 diversified preference pairs across 19 new judgment intents with **0 rejections and 0 duplicates**; wave 3 added 15 truth-source rows across 8 deterministic/hybrid intents (including `MALWARE_DETECTION_HASH`) with **0 rejections**.
- All 4 rejected `source_url_rejected` truth-source rows were from a single mutable CDN descriptor (`fx_fawaz_cdn.yaml` using `@latest`), which is excluded from this repository.
