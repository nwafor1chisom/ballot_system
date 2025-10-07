from brownie import Ballot, accounts
from scripts.helpful_scripts import get_account

def main():
    account = get_account()
    print(f"Deploying Ballot contract with account: {account}")

    # List of candidates for the ballot
    candidates = ["Alice", "Bob", "Charlie"]

    # Deploy the Ballot contract
    ballot = Ballot.deploy(candidates, {"from": account})
    print(f"Ballot deployed at: {ballot.address}\n")

    # Show initial candidates and votes
    print("Initial Candidates and Votes:")
    for i in range(len(candidates)):
        candidate = ballot.candidates(i)
        # candidate[0] = name (string), candidate[1] = votes (int)
        name = candidate[0]
        votes = candidate[1]
        print(f"{i}: {votes} - {name} votes")
    
    # Example: cast a vote for Alice (index 0)
    vote_index = 0
    tx = ballot.vote(vote_index, {"from": account})
    tx.wait(1)
    print(f"\nVoted for {candidates[vote_index]}")

    # Show updated candidates and votes
    print("\nUpdated Candidates and Votes:")
    for i in range(len(candidates)):
        candidate = ballot.candidates(i)
        name = candidate[0]
        votes = candidate[1]
        print(f"{i}: {votes} - {name} votes")
