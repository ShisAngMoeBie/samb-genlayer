# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }
import json
from dataclasses import dataclass
from genlayer import *

@allow_storage
@dataclass
class LaunchClaim:
    id: str
    token_name: str
    token_symbol: str
    chain: str
    launch_wallet: str
    website: str
    x_handle: str
    telegram: str
    status: str
    verdict: str
    score: u256
    reason: str

class SambLaunchVerifier(gl.Contract):
    """AI Jury token-launch verification for Ammora / GIWA.

    A launch team registers its wallet, website and socials. Validators
    fetch the website and judge whether wallet, website and socials
    belong to the same team. Two-way proof: the website should publish
    the launch wallet, and the socials should link back to the website.
    Testnet / Studio only. No funds are held or moved.
    """
    claims: TreeMap[str, LaunchClaim]
    claim_count: u256

    def __init__(self):
        self.claim_count = u256(0)

    @gl.public.write
    def register_launch(self, token_name: str, token_symbol: str, chain: str,
                        launch_wallet: str, website: str, x_handle: str,
                        telegram: str) -> str:
        if not website.startswith("https://"):
            raise Exception("Website must be https")
        if len(launch_wallet) != 42 or not launch_wallet.startswith("0x"):
            raise Exception("Invalid launch wallet")
        claim_id = token_symbol.lower() + "-" + launch_wallet.lower()
        if claim_id in self.claims:
            raise Exception("Launch already registered")
        self.claims[claim_id] = LaunchClaim(
            id=claim_id, token_name=token_name, token_symbol=token_symbol,
            chain=chain, launch_wallet=launch_wallet.lower(), website=website,
            x_handle=x_handle, telegram=telegram, status="pending",
            verdict="", score=u256(0), reason="")
        self.claim_count += u256(1)
        return claim_id

    def _judge(self, claim: LaunchClaim) -> dict:
        def evaluate() -> str:
            web_data = gl.nondet.web.render(claim.website, mode="text")
            task = f"""
You are an AI jury verifying a token launch on {claim.chain} (Ammora/GIWA).
Token: {claim.token_name} ({claim.token_symbol})
Claimed launch wallet: {claim.launch_wallet}
Claimed website: {claim.website}
Claimed X handle: {claim.x_handle}
Claimed Telegram: {claim.telegram}
Website content:
{web_data}

Decide whether the website proves the same team controls the launch
wallet and socials. Strong proof: website publishes the exact launch
wallet and links the claimed X/Telegram. Weak proof: only name/symbol
match. Contradiction: a different wallet or socials are published.
Respond only JSON:
{{"verdict": str}}
verdict is exactly one of "verified", "unproven", "mismatch".
"""
            result = gl.nondet.exec_prompt(task, response_format="json")
            return json.dumps(result, sort_keys=True)
        return json.loads(gl.eq_principle.strict_eq(evaluate))

    @gl.public.write
    def verify_launch(self, claim_id: str) -> None:
        if claim_id not in self.claims:
            raise Exception("Unknown claim")
        claim = self.claims[claim_id]
        if claim.status == "verified":
            raise Exception("Already verified")
        result = self._judge(claim)
        verdict = str(result.get("verdict", "unproven"))
        if verdict not in ("verified", "unproven", "mismatch"):
            verdict = "unproven"
        claim.verdict = verdict
        claim.score = u256(90 if verdict == "verified" else 50 if verdict == "unproven" else 10)
        claim.reason = "AI Jury verdict on website wallet/social proof: " + verdict
        claim.status = "verified" if claim.verdict == "verified" else "reviewed"
        self.claims[claim_id] = claim

    @gl.public.view
    def get_claim(self, claim_id: str) -> dict:
        c = self.claims[claim_id]
        return {"id": c.id, "token_name": c.token_name, "token_symbol": c.token_symbol,
                "chain": c.chain, "launch_wallet": c.launch_wallet, "website": c.website,
                "x_handle": c.x_handle, "telegram": c.telegram, "status": c.status,
                "verdict": c.verdict, "score": int(c.score), "reason": c.reason}

    @gl.public.view
    def get_claim_count(self) -> int:
        return int(self.claim_count)

    @gl.public.view
    def is_verified(self, claim_id: str) -> bool:
        return claim_id in self.claims and self.claims[claim_id].status == "verified"
