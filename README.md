# Telegraph Season II · Part 2 — Evaluation Pool Material (Track 03)

Independently curated and live-API-verified **Evaluation Pool Material** submitted by `driftwork-dev` (`0x2f3d6ee848dc5db584e880d448c5967e46d8df8d`) for the [Telegraph Hackathon — Season II · Part 2](https://anjoman.ai/dashboard/hackathon/season-2/part-2) (**Track 03: Evaluation Pool Material**).

- **License:** Apache-2.0
- **Network:** Ethereum Sepolia (`chain_id: 11155111`)
- **Missions Covered:**
  - **Mission 16 — Business & Commerce** (`telegraphprotocol/bounties#266`)
  - **Mission 17 — Healthcare & Life Sciences** (`telegraphprotocol/bounties#267`)
  - **Mission 18 — Science & Engineering** (`telegraphprotocol/bounties#268`)
- **Verified Live Total:** **931 active/admitted rows (834 `eligible` in Epoch 229 + 97 `admitted` queued for Epoch 230) — 917 unique `row_hash` values across 86 canonical intents** (876 `attested` preference pairs with reference `truth` + 55 public no-key `truth_source` rows across 12 deterministic/hybrid intents; multi-intent FX YAML descriptors are intentionally submitted once per intent).
- **Stuck Pools Activated:** All **7** previously stuck `2/3` judgment pools transitioned to **`active_epoch: 229` (`active_submitters: 3`)** on rollover.
- **Live Devnode Verification:**
  [`GET /api/evalpool/submissions/mine?submitter=0x2f3d6ee848dc5db584e880d448c5967e46d8df8d`](https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0x2f3d6ee848dc5db584e880d448c5967e46d8df8d)

## What is in this repository

- `INVENTORY.md` — per-intent `eligible`/`admitted` counts, provenance classes, primary source APIs, Epoch 229 pool activations, and full rejection disclosure.
- `inventory/admitted_manifest.json` — machine-readable manifest of every `eligible`/`admitted` `row_hash` and `case_id` (zero raw evaluation prompts/answers published).
- `truth_sources/*.yaml` — 41 no-key public HTTPS `truth_source` descriptors (all passing local schema/SSRF validation and active in Epoch 229).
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
- Grounded in live HTTPS/RPC responses captured on `2026-12-19` across official registries, security/threat feeds, macro agencies, weather/earth-science APIs, DeFi/on-chain RPCs, and authoritative standards/documentation.
- Zero rejections and zero duplicates across **635 consecutive rows** in Phase 2 (264), truth-source waves 3 & 4 (26), Phase 3 (163), and Phase 4 (182).
- All 4 `source_url_rejected` truth-source rows came from one mutable CDN descriptor (`fx_fawaz_cdn.yaml` using `@latest`), excluded from this repository.
