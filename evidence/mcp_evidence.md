# Telegraph MCP & Live Network Evidence — Season II · Part 2

Captured on `2026-12-19` UTC (Epoch `228`) by `driftwork-dev` (`0x2f3d6ee848dc5db584e880d448c5967e46d8df8d`).

## Environment
- **MCP Package:** `@telegraphprotocol/telegraph-protocol-mcp@2.4.3` (stdio JSON-RPC 2.0)
- **Client:** `driftwork-s2p2-client/1.0.0`
- **Network:** Ethereum Sepolia (`chain_id: 11155111`)
- **Devnode:** `https://devnode.telegraphprotocol.com`
- **Backend:** `https://backend.telegraphprotocol.com`
- **Auth Mode:** Anjoman API key (`driftwork-s2p2-mcp`, key secret redacted)
- **Testnet Faucet Claim:** `5.0` test USDC on Sepolia (`txHash`: `0x92ef70e6f7a1b848b203e846736b11fb0fd532b2a6909496db80e9121921fc13`)

## 1. MCP `telegraph_account` Output
```json
{
  "mode": "Anjoman account, through an API key",
  "balance": {
    "spendable_usd": "0",
    "total_usd": "0",
    "not_yet_charged_usd": "0",
    "withdrawal_requested": null
  },
  "spend_limit_per_message_usd": "none (the balance is the limit)",
  "totals": {
    "asks": 0,
    "cost_usd": 0,
    "not_yet_priced": 0,
    "need_attention": 0
  },
  "totals_cover": "Asks through the Telegraph ask API from any app on this account. Chats in the Anjoman app are not counted here; the balance above includes them.",
  "limits": {
    "spent_today_usd": 0.52,
    "daily_limit_usd": 5,
    "ask_budget_usd": 0.26,
    "counted_by": "this MCP server (TELEGRAPH_DAILY_LIMIT_USD), in TELEGRAPH_HOME/spend.json. Every app pointed at the same home folder shares this count; apps given different home folders each keep their own, and the account itself has no daily limit. An ask whose answer never arrived keeps its whole hold, because the account may have been billed for it. The count resets at midnight UTC."
  },
  "recent_asks": [],
  "top_up": "Add funds at https://anjoman.ai (sign in, then Deposit). This server cannot add funds."
}
```

## 2. MCP `telegraph_ranking` Outputs (Epoch 228)

### `CORPORATE_REGISTRY_LOOKUP_GENERAL` (Mission 16)
```json
{
  "epoch": 228,
  "next_ranking_in": "2h5m50s",
  "intents": {
    "CORPORATE_REGISTRY_LOOKUP_GENERAL": [
      {
        "rank": 1,
        "miner": "txlens",
        "score": 0.9999,
        "status": "active"
      },
      {
        "rank": 2,
        "miner": "vulnrank-triage",
        "score": 0.9999,
        "status": "active"
      },
      {
        "rank": 3,
        "miner": "livecert",
        "score": 0.9999,
        "status": "active"
      },
      {
        "rank": 4,
        "miner": "praman-compliance-miner",
        "score": 0.9999,
        "status": "active"
      },
      {
        "rank": 5,
        "miner": "webin-corp-lei-sec",
        "score": 0.9998,
        "status": "active"
      }
    ]
  }
}
```

### `VULNERABILITY_TRIAGE_GENERAL` (Mission 18)
```json
{
  "epoch": 228,
  "next_ranking_in": "2h5m49s",
  "intents": {
    "VULNERABILITY_TRIAGE_GENERAL": [
      {
        "rank": 1,
        "miner": "txlens",
        "score": 1,
        "status": "active"
      },
      {
        "rank": 2,
        "miner": "praman-compliance-miner",
        "score": 1,
        "status": "active"
      },
      {
        "rank": 3,
        "miner": "vulnrank-triage",
        "score": 0.9999,
        "status": "active"
      },
      {
        "rank": 4,
        "miner": "a1-preflight",
        "score": 0.9999,
        "status": "active"
      },
      {
        "rank": 5,
        "miner": "webin-vuln-cve",
        "score": 0.9997,
        "status": "active"
      }
    ]
  }
}
```

### `RESEARCH_QUERY_GENERAL` (Mission 17)
```text
{
  "epoch": 228,
  "next_ranking_in": "2h5m49s",
  "intents": "Not ranked yet: an ask goes to a miner the node's LLM picks."
}
```

## 3. Mission 16 Live Ask & Receipt Evidence (`/api/engine/ask/free-trial`)

Note: Direct paid `telegraph_ask` via MCP returned preflight `400 Insufficient escrow balance` because `depositUSDCFor` requires Sepolia ETH gas; the Anjoman account holds `5.0` test USDC from the faucet and used Anjoman's built-in `/api/engine/ask/free-trial` rail for the live mission request below.

- **Prompt:** `Look up corporate registry status for Equinor ASA (Norway org.nr 923609016).`
- **Routed Intent:** `CORPORATE_REGISTRY_LOOKUP_GENERAL` (v`2`, delivery: `specialist`)
- **Top-Ranked Miner:** `TxLens` (`miner_id: 6121`, `endpoint: /corporate-registry`, `served_rank: 1`)
- **Total Cost / Latency:** `$0.02` USD / `41494` ms
- **Primary Receipt Hash:** `0xb84e39f1fad57c210f1f3c4b372d7b8206d667336197895fffaa88e2041351a6` (`rail: escrow`, `epoch_id: 228`, `settlement: epoch`)
- **Signal Hash:** `0xf47dadff3d1e38af173047c9f35f4ce8c83f3658b66e8aae6f4f54ebe1a43edc`

### Multi-Miner Payments
- Miner `txlens` | Intent `CORPORATE_REGISTRY_LOOKUP_GENERAL` | `amount_uusdc`: `10000` | `receipt_hash`: `0xb84e39f1fad57c210f1f3c4b372d7b8206d667336197895fffaa88e2041351a6` | `signal_hash`: `0x3c3d453575b8277be7eaf00a822ac9ebab55b1cf5e304fdb1a23d25354f583db`
- Miner `vulnrank-triage` | Intent `CORPORATE_REGISTRY_LOOKUP_GENERAL` | `amount_uusdc`: `10000` | `receipt_hash`: `0xd02a920de52f8298f2a1ccf72e01230692cbe699ddda392f83528a4026d8bd7d` | `signal_hash`: `0x80d1c6addd460d9a68b704e15111d51f34ac7fcb4b24164edeb688b8b48744b2`

### Returned Answer Excerpt
> Equinor ASA (Norway org.nr 923 609 016) is shown as ACTIVE in the GLEIF Legal Entity Identifier register. I could not obtain a record from Norway's own register, the Brønnøysund Register Centre (Enhetsregisteret), so this is a secondary-source result. Two GLEIF-based lookups agree.
> 
> What the evidence establishes (as of retrieval on 2026-12-19):
> - Legal name: EQUINOR ASA
> - Status: ACTIVE
> - National registration number: 923 609 016. It matches the requested org.nr, and the record is for Norway (NO).
> - Incorporation/creation date: 1972-09-18
> - Registered legal address and headquarters: Forusbeen 50, 4035 Stavanger, Norway
> - LEI: OW6OFBNCKXC4US5C7523. LEI registration status is ISSUED, last updated 2026-09-16, next renewal 2027-11-09.
> - Registration authority code: RA000472
> - Legal form code: IQGE. This is the GLEIF entity-legal-form code. I did not decode it. The "ASA" in the name suggests ...

### Gap Finding That Directly Motivated Our Eval-Pool Dataset
Both `txlens` (rank #1) and `vulnrank-triage` (rank #2) relied on GLEIF as a secondary source and explicitly reported they could not query Norway's official Brønnøysund Register Centre (`Enhetsregisteret`). Our Track 03 dataset adds primary-source-verified evaluation rows grounded directly in `data.brreg.no`, Czech `ares.gov.cz`, Finnish `avoindata.prh.fi`, GLEIF, and SEC EDGAR.
