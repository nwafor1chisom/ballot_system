import pytest
from brownie import Ballot, accounts, reverts


@pytest.fixture
def ballot():
    # Deploy with 3 candidates
    candidates = ["Alice", "Bob", "Charlie"]
    return Ballot.deploy(candidates, {"from": accounts[0]})


def test_deployment(ballot):
    # Chairperson is deployer
    assert ballot.chairperson() == accounts[0]

    # Candidates initialized
    assert ballot.candidates(0)[1] == "Alice"
    assert ballot.candidates(1)[1] == "Bob"
    assert ballot.candidates(2)[1] == "Charlie"


def test_register_voter(ballot):
    # Only chairperson can register
    ballot.registerVoter(accounts[1], {"from": accounts[0]})
    voter = ballot.voters(accounts[1])
    assert voter[2] == 1  # weight = 1

    # Non-chairperson should fail
    with reverts("Only chairperson can call this"):
        ballot.registerVoter(accounts[2], {"from": accounts[1]})


def test_vote(ballot):
    ballot.registerVoter(accounts[1], {"from": accounts[0]})

    # Vote for Bob (candidate 1)
    tx = ballot.vote(1, {"from": accounts[1]})
    assert ballot.candidates(1)[2] == 1  # Bob vote count = 1

    # Event emitted
    assert tx.events["Voted"]["voter"] == accounts[1]
    assert tx.events["Voted"]["candidateId"] == 1

    # Cannot vote twice
    with reverts("You already voted"):
        ballot.vote(1, {"from": accounts[1]})


def test_delegate(ballot):
    ballot.registerVoter(accounts[1], {"from": accounts[0]})
    ballot.registerVoter(accounts[2], {"from": accounts[0]})

    # Account 1 delegates to Account 2
    tx = ballot.delegate(accounts[2], {"from": accounts[1]})
    assert tx.events["Delegated"]["from"] == accounts[1]
    assert tx.events["Delegated"]["to"] == accounts[2]

    # Account 2 votes for Alice
    ballot.vote(0, {"from": accounts[2]})

    # Alice should have 2 votes (1 from 2 and 1 delegated from 1)
    assert ballot.candidates(0)[2] == 2


def test_winner(ballot):
    ballot.registerVoter(accounts[1], {"from": accounts[0]})
    ballot.registerVoter(accounts[2], {"from": accounts[0]})

    ballot.vote(0, {"from": accounts[1]})  # Alice
    ballot.vote(1, {"from": accounts[2]})  # Bob

    # Chairperson votes for Alice
    ballot.vote(0, {"from": accounts[0]})

    winner = ballot.getWinner()
    assert winner[1] == "Alice"
    assert winner[2] == 2  # Alice has 2 votes
