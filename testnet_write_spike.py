import json, urllib.request, urllib.parse
from stellar_sdk import Keypair, Network, Server, TransactionBuilder
kp=Keypair.random()
print("testnet_account", kp.public_key)
# friendbot fund (testnet only, throwaway)
url="https://friendbot.stellar.org/?"+urllib.parse.urlencode({"addr":kp.public_key})
req=urllib.request.Request(url, headers={"User-Agent":"OrbitPulse-spike/1.0"})
with urllib.request.urlopen(req, timeout=30) as r:
    print("friendbot_status", r.status)
server=Server("https://horizon-testnet.stellar.org")
acct=server.load_account(kp.public_key)
raw=server.accounts().account_id(kp.public_key).call()
print("balance", raw["balances"][0]["balance"], "seq", acct.sequence)
tx=(TransactionBuilder(acct, Network.TESTNET_NETWORK_PASSPHRASE, base_fee=1000)
    .add_time_bounds(0,0)
    .append_manage_data_op(data_name="orbitpulse_proof", data_value=b"live-2026-12-19")
    .build())
tx.sign(kp)
resp=server.submit_transaction(tx)
print(json.dumps({"hash":resp.get("hash"),"ledger":resp.get("ledger"),"successful":resp.get("successful")}))
# read back data entry
acct2=server.load_account(kp.public_key)
raw2=server.accounts().account_id(kp.public_key).call()
print("data_entries", raw2.get("data"))
