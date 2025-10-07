from brownie import accounts, network

LOCAL_BLOCKCHAIN_ENVIRONMENTS = ["development", "ganache-local"]

# Your initial candidate names
candidates_list = [b"Alice", b"Bob", b"Charlie"]

def get_account(index=None, id=None):
    if index is not None:
        return accounts[index]
    if id is not None:
        return accounts.load(id)
    if network.show_active() in LOCAL_BLOCKCHAIN_ENVIRONMENTS:
        return accounts[0]
    # For testnets like Sepolia, you must set your private key in brownie-config.yaml
    from brownie import config
    return accounts.add(config["wallets"]["from_key"])
