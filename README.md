# Telegraph Season II · Part 2 — Evaluation Pool Material (Track 03)

Independently curated and live-API-verified **Evaluation Pool Material** submitted by `driftwork-dev` (`0x2f3d6ee848dc5db584e880d448c5967e46d8df8d`) for the [Telegraph Hackathon — Season II · Part 2](https://anjoman.ai/dashboard/hackathon/season-2/part-2) (**Track 03: Evaluation Pool Material**).

- **License:** Apache-2.0
- **Network:** Ethereum Sepolia (`chain_id: 11155111`)
- **Missions Covered:**
  - **Mission 16 — Business & Commerce** (`telegraphprotocol/bounties#266`)
  - **Mission 17 — Healthcare & Life Sciences** (`telegraphprotocol/bounties#267`)
  - **Mission 18 — Science & Engineering** (`telegraphprotocol/bounties#268`)
- **Verified Live Total (`2026-12-21T04:30Z`):** **1,952 `eligible` rows (`0` `admitted`; 64 historical `rejected` of 2,016 total) — 1,919 unique `row_hash` values across ALL 136 / 136 canonical intents (100.0%) — ALL 136 / 136 intents at ≥10 rows (`min=10, max=40`)** (1,739 `attested` preference pairs with reference `truth` + 213 public no-key `truth_source` rows; multi-intent FX YAML descriptors are intentionally submitted once per intent).
- **Stuck Pools Activated / Queued:**
  - **7 pools unlocked & active in Epoch 229** (`active_epoch: 229`, `active_submitters: 3`): `AGENT_TASK_GENERAL`, `CLOUD_RESOURCE_USAGE_GENERAL`, `CONTENT_VERIFICATION_GENERAL`, `FARE_RULE_VERIFY_GENERAL`, `LANGUAGE_GENERATION_GENERAL`, `SEMANTIC_SIMILARITY_GENERAL`, `TEXT_GENERATION_GENERAL`.
  - **4 additional `2/3` pools unlocked & active in Epoch 230** (`active_epoch: 230`, `active_submitters: 3`): `VIDEO_VERIFICATION_GENERAL`, `IMAGE_VERIFICATION_GENERAL`, `MEDIA_AUTHENTICITY_CHECK_GENERAL`, `DEEPFAKE_DETECTION_GENERAL`.
  - **Phase 15 + TS14 (`102` rows now `eligible`):** +10 `attested` preference pairs each across 10 intents (`WALLET_BALANCE_CHECK_GENERAL`, `TOKEN_TOTAL_SUPPLY_VERIFY_GENERAL`, `SLA_COMPLIANCE_GENERAL`, `SEMANTIC_SIMILARITY_GENERAL`, `PURCHASE_ORDER_VERIFY_GENERAL`, `ONCHAIN_TX_LOOKUP_GENERAL`, `LIQUIDITY_DEPTH_VERIFY_GENERAL`, `EMBEDDING_GENERATION_GENERAL`, `CONTRACT_OBLIGATION_AUDIT_GENERAL`, `CLOUD_RESOURCE_USAGE_GENERAL`) plus +2 no-key `truth_source` descriptors (`stock_stockanalysis_quote.yaml`, `stock_stockanalysis_api_mirror.yaml`) for `STOCK_PRICE_US_EQUITY`, bringing all **136 / 136** canonical intents to **≥10 rows**.
- **5 additional `2/3` pools unlocked in Phase 14** (`submitters: 3`, `admitted: 10` each, live in active snapshot, `esub=3, snap_sub=3`): `FLIGHT_AVAILABILITY_GENERAL`, `HOTEL_AVAILABILITY_GENERAL`, `KYC_BIOMETRIC_LIVENESS_GENERAL`, `SPEECH_TO_TEXT_GENERAL`, `TEXT_TO_SPEECH_GENERAL`.
- **Acceptance Integrity:** 1,952 / 2,016 `eligible` (**96.8%** overall, including **1,187 consecutive zero-rejection rows** across Phase 2–8 and TS3–TS7; plus **467 / 467** trailing zero-rejection rows across tail of Phase 9 through Phase 15 + TS14; all 64 historical rejections — 52 early Phase 1, 4 mutable `@latest` CDN, and 8 Phase 9 templated media `near_duplicate`s — disclosed in `INVENTORY.md`).
- **Honest Scope (136/136 Coverage):** The **8 private-API / raw-media intents** (`FLIGHT_AVAILABILITY_GENERAL`, `HOTEL_AVAILABILITY_GENERAL`, `KYC_BIOMETRIC_LIVENESS_GENERAL`, `PACKAGE_STATUS_GENERAL`, `SPEECH_TO_TEXT_GENERAL`, `TEXT_TO_SPEECH_GENERAL`, `TRAVEL_TRANSIT_LOCK_GENERAL`, `TWITTER_SEARCH_GENERAL`) are covered in Phase 14 with **10 honest supplied-context, arithmetic, standards-compliance, and abstention preference pairs each** (zero fabricated live GDS/PNR/carrier/biometric/audio/X data; max trigram Jaccard `0.056`, HTTP-200 primary standards cited).
- **Live Devnode Verification:**
  [`GET /api/evalpool/submissions/mine?submitter=0x2f3d6ee848dc5db584e880d448c5967e46d8df8d`](https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0x2f3d6ee848dc5db584e880d448c5967e46d8df8d)

## Visual Walkthrough & Evidence Charts

- **Narrated Demo Video (`2m 02s`, `1280×720` H.264 MP4):** [Download / watch `telegraph_s2p2_demo.mp4` (`v1.0-demo` Release)](https://github.com/driftwork-dev/telegraph-eval-pool-s2p2/releases/tag/v1.0-demo)
- **Official Season II · Part 2 Registration ID:** `259ec146-2ef0-49e9-927e-bb409fd87cb6` (`driftwork-dev`, `EVAL` track)

| Coverage Overview (Top 18 Intents) | Milestone Progression & Provenance |
|---|---|
| ![Coverage Overview](./evidence/charts/coverage_overview.png) | ![Milestone Progression](./evidence/charts/milestone_progression.png) |

![End-to-End Verification Pipeline](./evidence/charts/verification_architecture.png)

## What is in this repository

- `INVENTORY.md` — per-intent `eligible` counts, provenance classes, primary source APIs, Epoch 229/230 pool activations, uncovered-intent rationale, and full rejection disclosure.
- `inventory/admitted_manifest.json` — machine-readable manifest of every `eligible` `row_hash` and `case_id` (zero raw evaluation prompts/answers published).
- `truth_sources/*.yaml` — **180** no-key public HTTPS `truth_source` descriptors across **68 / 136** canonical intents (all passing local schema/SSRF validation and live devnode admission: **180 / 180 live/eligible** (incl. TS14 for `STOCK_PRICE_US_EQUITY`), including TS11 advancing `TASK_EXECUTION_QUALITY_GENERAL` to `2/3` and deepening `SSL_VERIFICATION_CERT`/`MALWARE_DETECTION_HASH`/`URL_SCAN_VERDICT`/`STOCK_PRICE_US_EQUITY` to `18`/`17`/`15`/`13` active sources, plus TS12/TS13 seeding 28 previously unseeded intents).
- `scripts/validate_truth_sources.py` — zero-dependency schema and SSRF/security validator (with optional `--live-probe`).
- `tests/test_truth_sources.py` — unit & negative security tests.
- `DEMO.md` — concise 3-minute reproducible reviewer walkthrough (inputs, outputs, error cases, costs, limitations).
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
