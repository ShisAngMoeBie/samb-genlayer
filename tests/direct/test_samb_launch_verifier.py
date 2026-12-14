WALLET = "0x2b6AD79Ee4B2c6158Eed275E0B7eb4FfD3884aF7"

def test_register_and_views(direct_vm, direct_deploy, direct_alice):
    c = direct_deploy("contracts/samb_launch_verifier.py")
    direct_vm.sender = direct_alice
    cid = c.register_launch("Samb", "SAMB", "GIWA Sepolia", WALLET,
                            "https://shisangmoebie.github.io/SMUSE/",
                            "@ShisAngMoeBie", "@aicryptoagents")
    assert c.get_claim_count() == 1
    claim = c.get_claim(cid)
    assert claim["status"] == "pending"
    assert claim["launch_wallet"] == WALLET.lower()
    assert c.is_verified(cid) is False

def test_duplicate_and_bad_inputs(direct_vm, direct_deploy, direct_alice):
    c = direct_deploy("contracts/samb_launch_verifier.py")
    direct_vm.sender = direct_alice
    c.register_launch("Samb", "SAMB", "GIWA Sepolia", WALLET,
                      "https://example.com", "@x", "@y")
    with direct_vm.expect_revert("Launch already registered"):
        c.register_launch("Samb", "SAMB", "GIWA Sepolia", WALLET,
                          "https://example.com", "@x", "@y")
    with direct_vm.expect_revert("Website must be https"):
        c.register_launch("Bad", "BAD", "GIWA Sepolia", WALLET,
                          "http://example.com", "@x", "@y")
    with direct_vm.expect_revert("Invalid launch wallet"):
        c.register_launch("Bad", "BAD2", "GIWA Sepolia", "0x123",
                          "https://example.com", "@x", "@y")
