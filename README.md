# Telegraph Season II · Part 2 — Evaluation Pool Material (Track 03)

Independently curated and live-API-verified **Evaluation Pool Material** submitted by `driftwork-dev` (`0x2f3d6ee848dc5db584e880d448c5967e46d8df8d`) for the [Telegraph Hackathon — Season II · Part 2](https://anjoman.ai/dashboard/hackathon/season-2/part-2) (**Track 03: Evaluation Pool Material**).

- **License:** Apache-2.0
- **Network:** Ethereum Sepolia (`chain_id: 11155111`)
- **Missions Covered:**
  - **Mission 16 — Business & Commerce** (`telegraphprotocol/bounties#266`)
  - **Mission 17 — Healthcare & Life Sciences** (`telegraphprotocol/bounties#267`)
  - **Mission 18 — Science & Engineering** (`telegraphprotocol/bounties#268`)
- **Verified Live Total (`2026-12-20T06:03:38Z`):** **1770 active/queued rows (1700 `eligible` in **Epoch 232** + 70 `admitted`) — 1737 unique `row_hash` values across 128 / 136 canonical intents — ALL 116 / 116 attested intents at ≥10 rows** (1559 `attested` preference pairs with reference `truth` + 211 public no-key `truth_source` rows across 12 deterministic/hybrid intents; multi-intent FX YAML descriptors are intentionally submitted once per intent).
- **Stuck Pools Activated / Queued:**
  - **7 pools unlocked & active in Epoch 229** (`active_epoch: 229`, `active_submitters: 3`): `AGENT_TASK_GENERAL`, `CLOUD_RESOURCE_USAGE_GENERAL`, `CONTENT_VERIFICATION_GENERAL`, `FARE_RULE_VERIFY_GENERAL`, `LANGUAGE_GENERATION_GENERAL`, `SEMANTIC_SIMILARITY_GENERAL`, `TEXT_GENERATION_GENERAL`.
  - **4 additional `2/3` pools unlocked & active in Epoch 230** (`active_epoch: 230`, `active_submitters: 3`): `VIDEO_VERIFICATION_GENERAL`, `IMAGE_VERIFICATION_GENERAL`, `MEDIA_AUTHENTICITY_CHECK_GENERAL`, `DEEPFAKE_DETECTION_GENERAL`.
- **Acceptance Integrity:** 1,770 / 1,834 active/queued (**96.5%** overall, including **1,187 consecutive zero-rejection rows** across Phase 2–8 and TS3–TS7; plus **285 / 285** trailing zero-rejection rows across tail of Phase 9, Phase 10a/10b, Phase 11, TS8, Phase 12, TS9, TS10, TS11, TS12, TS13, and Phase 13; all 64 historical rejections — 52 early Phase 1, 4 mutable `@latest` CDN, and 8 Phase 9 templated media `near_duplicate`s — disclosed in `INVENTORY.md`).
- **Honest Scope:** The **8 remaining canonical intents** require private GDS/PNR/carrier APIs, authenticated X/Twitter search, or real biometric/audio fixtures and are intentionally left uncovered rather than fabricating data.
- **Live Devnode Verification:**
  [`GET /api/evalpool/submissions/mine?submitter=0x2f3d6ee848dc5db584e880d448c5967e46d8df8d`](https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0x2f3d6ee848dc5db584e880d448c5967e46d8df8d)

## What is in this repository

- `INVENTORY.md` — per-intent `eligible`/`admitted` counts, provenance classes, primary source APIs, Epoch 229/230 pool activations, uncovered-intent rationale, and full rejection disclosure.
- `inventory/admitted_manifest.json` — machine-readable manifest of every `eligible`/`admitted` `row_hash` and `case_id` (zero raw evaluation prompts/answers published).
- `truth_sources/*.yaml` — **178** no-key public HTTPS `truth_source` descriptors across **68 / 136** canonical intents (all passing local schema/SSRF validation: **141 live/eligible in Epoch 232** + **37 newly admitted in TS11–TS13 queued for Epoch 233** (`07:42Z`), including TS11 advancing `TASK_EXECUTION_QUALITY_GENERAL` to `2/3` and reinforcing `SSL_VERIFICATION_CERT`/`URL_SCAN_VERDICT`/`MALWARE_DETECTION_HASH`/`STOCK_PRICE_US_EQUITY`, plus TS12/TS13 seeding 28 previously unseeded intents; live HTTP audit `178/178` `200 OK`!).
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
- All 64 rejected rows (`52 near_duplicate` from early Phase 1 + `4 source_url_rejected` from mutable `fx_fawaz_cdn.yaml` using `@latest` + `8 near_duplicate` from templated Phase 9 media prompts) are disclosed in `INVENTORY.md`; the mutable CDN descriptor is excluded from this repository.
