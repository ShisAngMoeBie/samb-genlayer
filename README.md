# Samb GenLayer — AI Jury Token Launch Verification 🩵🦞

Origami light-blue mascot with red lobster + sunglasses — muse.ai / AI CRYPTO AGENTS theme.

GenLayer intelligent contract that verifies a token launch on **Ammora / GIWA**:
validators fetch the launch website and judge whether the launch wallet,
website, X and Telegram belong to the same team (two-way proof). Verdicts:
`verified` / `unproven` / `mismatch` with a 0–100 score and reason.

Built from official boilerplate
https://github.com/genlayerlabs/genlayer-project-boilerplate
commit `e685f1f12c4c357787d48390692a654baf576f03` (MIT).

## Contract
- `register_launch(token_name, token_symbol, chain, launch_wallet, website, x_handle, telegram)`
- `verify_launch(claim_id)` — AI Jury via web render + LLM, strict equivalence
- Views: `get_claim`, `get_claim_count`, `is_verified`
- Testnet/Studio only. No funds held or moved.

## Test / deploy
```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/pytest tests/direct/ -v
genlayer deploy   # Studio testnet
```

## Join me — referrals & channels
- Orbinum ORB-LX55UZ: https://app.orbinum.network/community?ref=ORB-LX55UZ
- Ammora ref 2li1au: https://ammora.org/waitlist?ref=2li1au
- Website: https://shisangmoebie.github.io
- GitHub: https://github.com/ShisAngMoeBie
- X: https://x.com/ShisAngMoeBie
- Telegram: https://t.me/aicryptoagents

## Deployment (GenLayer Studio / studionet, chain 61999)
- Contract: `0x991a06dDB33f8e04857481b98147991a644A8C58`
- Deploy tx: https://explorer-studio.genlayer.com/tx/0x5db568ffb881996a00abc2d777bfb22ea225c975df4b8dd8ee1f476e997a602a
- First claim SAMB registered: https://explorer-studio.genlayer.com/tx/0x26794d9e0fad9c0173f4754a878e2bbbe2953a505491e630d4b02a1daa4e05d3
- Deployer/agent wallet: `0x4292E33399BFD21D37EF9E6638eBb222C66F4a13`

- AI Jury verify_launch SAMB: verdict verified, score 90: https://explorer-studio.genlayer.com/tx/0x5ec29609ae3012be479a4fd4c352ac1002f203af42c695bf7055f60a8ace3421
- v1 contract 0x46D44e25ac42E142d21d19eCceE2fe0e34698B49 (strict_eq free-text, Undetermined; superseded by v2 verdict-only)
