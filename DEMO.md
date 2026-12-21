# Reviewer Walkthrough (3-Minute Reproducible Demo)

> **Narrated Demo Video (`2m 02s` MP4):** [`v1.0-demo` Release](https://github.com/driftwork-dev/telegraph-eval-pool-s2p2/releases/tag/v1.0-demo)  
> **Evidence Charts:** [`coverage_overview.png`](./evidence/charts/coverage_overview.png) · [`milestone_progression.png`](./evidence/charts/milestone_progression.png) · [`verification_architecture.png`](./evidence/charts/verification_architecture.png)  
> **Official Part 2 Entry ID:** `259ec146-2ef0-49e9-927e-bb409fd87cb6`

**Entrant:** `driftwork-dev` (`0x2f3d6ee848dc5db584e880d448c5967e46d8df8d`)
**Track:** Season II · Part 2 — Track 03 (`Evaluation Pool Material`)
**Network:** Ethereum Sepolia (`chain_id: 11155111`)
**Snapshot:** `2026-12-21T04:30:21Z` (**1,952** live rows = **1,952 `eligible`** + **0 `admitted`**; **1,919** unique `row_hash`es; **136 / 136** canonical intents, all ≥10 rows (`min=10, max=40`); **180** validated `truth_source` YAMLs; trailing zero-rejection streak **467**)

## 1. Validate all 180 `truth_source` descriptors locally (~5 seconds)

```bash
python3 scripts/validate_truth_sources.py
python3 -m unittest discover -s tests -v
```

Expected: all 180 YAML descriptors pass schema, TLS-only, no-key, and SSRF validation; unit & negative security tests pass (rejects `http://`, private IPs, `@latest` mutable CDN paths, embedded API keys).

## 2. Independently verify live rows on devnode (~5 seconds)

```bash
curl -sS "https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0x2f3d6ee848dc5db584e880d448c5967e46d8df8d" | jq '{count, sample: .rows[0] | {intent_id, status, provenance_class, row_hash}}'
curl -sS "https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=FLIGHT_AVAILABILITY_GENERAL" | jq '{intent_id, by_state, submitters, eligible_submitters}'
```

Compare live `row_hash` values against `inventory/admitted_manifest.json` (zero raw prompts, answers, or `truth` strings are published here).

## 3. Check stuck-pool unlocks (16 total)

- **Epoch 229 (7 active pools, 3/3 submitters):** `AGENT_TASK_GENERAL`, `CLOUD_RESOURCE_USAGE_GENERAL`, `CONTENT_VERIFICATION_GENERAL`, `FARE_RULE_VERIFY_GENERAL`, `LANGUAGE_GENERATION_GENERAL`, `SEMANTIC_SIMILARITY_GENERAL`, `TEXT_GENERATION_GENERAL`.
- **Epoch 230 (4 active pools, 3/3 submitters):** `VIDEO_VERIFICATION_GENERAL`, `IMAGE_VERIFICATION_GENERAL`, `MEDIA_AUTHENTICITY_CHECK_GENERAL`, `DEEPFAKE_DETECTION_GENERAL`.
- **Phase 14 (5 active pools, 2/3 → 3/3 submitters, `esub=3, snap_sub=3`):** `FLIGHT_AVAILABILITY_GENERAL`, `HOTEL_AVAILABILITY_GENERAL`, `KYC_BIOMETRIC_LIVENESS_GENERAL`, `SPEECH_TO_TEXT_GENERAL`, `TEXT_TO_SPEECH_GENERAL`.
- **Phase 15 + TS14 (102 rows now `eligible`):** +10 `attested` pairs across each of 10 intents (`CLOUD_RESOURCE_USAGE_GENERAL`, `CONTRACT_OBLIGATION_AUDIT_GENERAL`, `EMBEDDING_GENERATION_GENERAL`, `LIQUIDITY_DEPTH_VERIFY_GENERAL`, `ONCHAIN_TX_LOOKUP_GENERAL`, `PURCHASE_ORDER_VERIFY_GENERAL`, `SEMANTIC_SIMILARITY_GENERAL`, `SLA_COMPLIANCE_GENERAL`, `TOKEN_TOTAL_SUPPLY_VERIFY_GENERAL`, `WALLET_BALANCE_CHECK_GENERAL`) plus +2 no-key `STOCK_PRICE_US_EQUITY` YAML descriptors, bringing all 136 / 136 intents to ≥10 `eligible` rows.

## 4. Inspect real MCP usage evidence & error cases

- `evidence/mcp_evidence.md` — redacted `@telegraphprotocol/telegraph-protocol-mcp@2.4.3` stdio run, Epoch 228 rankings, and live Mission 16 ask (`$0.02` Sepolia testnet receipt `0xb84e39f1fad57c210f1f3c4b372d7b8206d667336197895fffaa88e2041351a6`).
- `INVENTORY.md` — full disclosure of all 64 historical rejections (52 early Phase 1 `near_duplicate`s, 4 mutable `@latest` CDN `source_url_rejected` rows removed from the repo, and 8 Phase 9 templated media `near_duplicate`s), plus Phase 14's honest supplied-context / abstention design for the 8 private-API/raw-media intents.

## 5. Costs & Limitations

- **Out-of-pocket cost:** `$0.00` (all primary sources are public no-key HTTPS/RPC endpoints; Sepolia testnet MCP test used `$0.02` testnet escrow).
- **Limitations:** Phase 14 covers the 8 private-API/raw-media intents with honest supplied-context verification, arithmetic, standards compliance, and abstention cases rather than live GDS/PNR/carrier/biometric/audio/X API data. Raw evaluation prompts and reference `truth` texts are deliberately omitted from this public repo.
