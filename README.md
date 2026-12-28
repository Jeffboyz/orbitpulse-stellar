# OrbitPulse — Stellar anomaly → hash → proof

**Stellar Hacks: Full Orbit** ($10,000 XLM / 10 slots, deadline 30 Dec 2026 03:00 WIB)

OrbitPulse turns Stellar network anomalies into verifiable on-chain proof:
live Horizon pulse → spike detection vs rolling median → `manage_data` proof
transaction anyone can open in the explorer. Alerts you don't have to trust,
because the chain carries the receipt.

## How it works
1. **Read (live):** `index.html` fetches the last 20 ledgers from Horizon
   testnet (`/ledgers?order=desc&limit=20`, 10s timeout) and shows latest
   ledger, tx count, rolling median, and anomaly count. Guardrail: if Horizon
   is unreachable it shows an honest retry message — never stale numbers
   dressed as live.
2. **Detect:** a ledger is flagged when its successful-transaction count
   deviates ≥50% from the 20-ledger median.
3. **Prove (write):** `testnet_write_spike.py` anchors proof on-chain with a
   `manage_data` operation (friendbot-funded throwaway testnet account,
   secret never stored), then reads the data entry back.

## Live evidence (re-verified 28 Dec 2026, ~16:28 WIB)
- Horizon testnet latest ledger **6485286** (2026-12-28T09:28:11Z), 44 tx,
  median 29 tx over 20 ledgers, **1 anomaly** flagged (the latest ledger
  itself, +52% vs median).
- Proof tx **Successful**, ledger **6391984**:
  https://stellar.expert/explorer/testnet/tx/ff81134df5f3a7f7b8d2bca8b74aed47ea7b7a587095450c024d0e1496750004
  Data entry `orbitpulse_proof = live-2026-12-19` on throwaway testnet
  account `GAGPWNDKKAEJQTV25QMV26VS3FBSKWOV5YFQIIQJTAY5UKAAGQH6MEC3`.

## Run it
- UI: open `index.html` in any browser (no build, no API key) — it fetches
  the live pulse on load.
- Write spike: `pip install stellar-sdk && python3 testnet_write_spike.py`
  (testnet only; creates a fresh throwaway account each run).

## Honest limits
Testnet only; no Soroban contract; the write path runs via the Python spike,
not yet from the browser UI. Payout wallet at submission is the entrant's own
wallet.
