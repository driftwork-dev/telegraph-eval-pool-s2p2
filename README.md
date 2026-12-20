# Telegraph Season II · Part 2 — Evaluation Pool Material (Track 03)

Independently curated and live-API-verified **Evaluation Pool Material** submitted by `driftwork-dev` (`0x2f3d6ee848dc5db584e880d448c5967e46d8df8d`) for the [Telegraph Hackathon — Season II · Part 2](https://anjoman.ai/dashboard/hackathon/season-2/part-2) (**Track 03: Evaluation Pool Material**).

- **License:** Apache-2.0
- **Network:** Ethereum Sepolia (`chain_id: 11155111`)
- **Missions Covered:**
  - **Mission 16 — Business & Commerce** (`telegraphprotocol/bounties#266`)
  - **Mission 17 — Healthcare & Life Sciences** (`telegraphprotocol/bounties#267`)
  - **Mission 18 — Science & Engineering** (`telegraphprotocol/bounties#268`)
- **Verified Live Total (`2026-12-20T00:36Z`):** **1454 active/queued rows (1339 `eligible` in Epoch 230 + 115 `admitted` queued for Epoch 231) — 1433 unique `row_hash` values across 128 / 136 canonical intents** (1336 `attested` preference pairs with reference `truth` + 118 public no-key `truth_source` rows across 12 deterministic/hybrid intents; multi-intent FX YAML descriptors are intentionally submitted once per intent).
- **Stuck Pools Activated / Queued:**
  - **7 pools unlocked & active in Epoch 229** (`active_epoch: 229`, `active_submitters: 3`): `AGENT_TASK_GENERAL`, `CLOUD_RESOURCE_USAGE_GENERAL`, `CONTENT_VERIFICATION_GENERAL`, `FARE_RULE_VERIFY_GENERAL`, `LANGUAGE_GENERATION_GENERAL`, `SEMANTIC_SIMILARITY_GENERAL`, `TEXT_GENERATION_GENERAL`.
  - **4 additional `2/3` pools unlocked & active in Epoch 230** (`active_epoch: 230`, `active_submitters: 3`): `VIDEO_VERIFICATION_GENERAL`, `IMAGE_VERIFICATION_GENERAL`, `MEDIA_AUTHENTICITY_CHECK_GENERAL`, `DEEPFAKE_DETECTION_GENERAL`.
  - **9 additional `2/3` `truth_source` quorums brought to `3/3+` submitters (wave 7, queued for next freeze):** `ASSET_RESERVE_ATTESTATION_GENERAL`, `CRYPTO_YIELD_RATE_GENERAL`, `FINANCIAL_DATA_GENERAL`, `GAME_RESULT_GENERAL`, `IP_GEOLOCATION_GENERAL`, `MINING_HASHPRICE_VERIFY_GENERAL` (4 total), `SANCTIONS_SCREENING_MATCH_GENERAL`, `TOKEN_HOLDER_COUNT_GENERAL` (4 total), `VULNERABILITY_TRIAGE_GENERAL`.
- **Consecutive Zero-Rejection Streak:** **1187 / 1187** rows accepted with **0 rejections and 0 duplicates** after `2026-12-19T17:13:39Z`.
- **Honest Scope:** The **8 remaining canonical intents** require private GDS/PNR/carrier APIs, authenticated X/Twitter search, or real biometric/audio fixtures and are intentionally left uncovered rather than fabricating data.
- **Live Devnode Verification:**
  [`GET /api/evalpool/submissions/mine?submitter=0x2f3d6ee848dc5db584e880d448c5967e46d8df8d`](https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0x2f3d6ee848dc5db584e880d448c5967e46d8df8d)

## What is in this repository

- `INVENTORY.md` — per-intent `eligible`/`admitted` counts, provenance classes, primary source APIs, Epoch 229/230 pool activations, uncovered-intent rationale, and full rejection disclosure.
- `inventory/admitted_manifest.json` — machine-readable manifest of every `eligible`/`admitted` `row_hash` and `case_id` (zero raw evaluation prompts/answers published).
- `truth_sources/*.yaml` — 97 no-key public HTTPS `truth_source` descriptors (all passing local schema/SSRF validation; 41 active since Epoch 229 + 19 admitted across waves 5 & 6 + 37 admitted in wave 7 queued for the next freeze).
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
- Grounded in live HTTPS/RPC responses captured on `2026-12-19` across official registries, security/threat feeds, macro/rate agencies, weather/earth-science APIs, maritime AIS, Sentinel-2 STAC, NASA media archives, USPS Notice 123 / DMM, eCFR, DeFi/PoS RPCs, and authoritative standards/documentation.
- All 56 rejected rows (`52 near_duplicate` from early Phase 1 + `4 source_url_rejected` from mutable `fx_fawaz_cdn.yaml` using `@latest`) are disclosed in `INVENTORY.md`; the mutable CDN descriptor is excluded from this repository.
