import { readFileSync } from "fs";
import { createClient, createAccount } from "genlayer-js";
import { studionet } from "genlayer-js/chains";
const wallet = JSON.parse(readFileSync(process.env.GENLAYER_WALLET_FILE || (process.env.HOME + "/.genlayer-wallet.json"),"utf8"));
const account = createAccount(wallet.private_key.startsWith("0x") ? wallet.private_key : "0x"+wallet.private_key);
console.log("deployer", account.address);
const client = createClient({ chain: studionet, account });
try { await client.initializeConsensusSmartContract(); } catch(e){ console.log("init", String(e).slice(0,200)); }
const code = new Uint8Array(readFileSync("contracts/samb_launch_verifier.py"));
const fees = await client.estimateTransactionFees();
console.log("fees", JSON.stringify(fees,(k,v)=>typeof v==="bigint"?v.toString():v).slice(0,500));
const hash = await client.deployContract({ code, args: [], fees: {distribution: fees.distribution, feeValue: fees.feeValue} });
console.log("deploy_tx", hash);
const receipt = await client.waitForTransactionReceipt({ hash, status: "ACCEPTED", retries: 200, interval: 3000 });
console.log(JSON.stringify(receipt, (k,v)=>typeof v==="bigint"?v.toString():v).slice(0,3000));
