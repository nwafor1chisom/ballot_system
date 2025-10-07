// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract Ballot {
    address public chairperson;

    struct Voter {
        address delegate; // person delegated to
        uint vote;        // index of the voted candidate
        uint weight;      // weight is accumulated by delegation
        bool voted;       // if true, that person already voted
    }

    struct Candidate {
        uint id;
        string name;
        uint voteCount;
    }

    mapping(address => Voter) public voters;
    Candidate[] public candidates;

    // Events
    event VoterRegistered(address voter);
    event Voted(address indexed voter, uint candidateId);
    event Delegated(address indexed from, address indexed to);

    modifier onlyChairperson() {
        require(msg.sender == chairperson, "Only chairperson can call this");
        _;
    }

    constructor(string[] memory candidateNames) {
        chairperson = msg.sender;
        voters[chairperson].weight = 1;

        // Initialize candidates
        for (uint i = 0; i < candidateNames.length; i++) {
            candidates.push(Candidate({
                id: i,
                name: candidateNames[i],
                voteCount: 0
            }));
        }
    }

    // Chairperson registers a voter
    function registerVoter(address voterAddr) external onlyChairperson {
        require(!voters[voterAddr].voted, "Already voted");
        require(voters[voterAddr].weight == 0, "Already registered");

        voters[voterAddr].weight = 1;
        emit VoterRegistered(voterAddr);
    }

    // Delegate your vote to another voter
    function delegate(address to) external {
        Voter storage sender = voters[msg.sender];
        require(sender.weight > 0, "You have no right to vote");
        require(!sender.voted, "You already voted");
        require(to != msg.sender, "Cannot delegate to yourself");

        // Forward the delegation as long as "to" also delegated
        while (voters[to].delegate != address(0)) {
            to = voters[to].delegate;
            require(to != msg.sender, "Delegation loop detected");
        }

        sender.voted = true;
        sender.delegate = to;

        Voter storage delegate_ = voters[to];
        if (delegate_.voted) {
            // If delegate already voted, add weight directly to the chosen candidate
            candidates[delegate_.vote].voteCount += sender.weight;
        } else {
            // If delegate did not vote yet, add weight to them
            delegate_.weight += sender.weight;
        }

        emit Delegated(msg.sender, to);
    }

    // Cast a vote
    function vote(uint candidateId) external {
        Voter storage sender = voters[msg.sender];
        require(sender.weight > 0, "You have no right to vote");
        require(!sender.voted, "You already voted");
        require(candidateId < candidates.length, "Invalid candidate ID");

        sender.voted = true;
        sender.vote = candidateId;

        // Add the vote weight to candidate
        candidates[candidateId].voteCount += sender.weight;

        emit Voted(msg.sender, candidateId);
    }

    // Get candidate details
    function getCandidate(uint candidateId) external view returns (uint id, string memory name, uint voteCount) {
        require(candidateId < candidates.length, "Invalid candidate ID");
        Candidate storage candidate = candidates[candidateId];
        return (candidate.id, candidate.name, candidate.voteCount);
    }

    // Find the winning candidate
    function getWinner() external view returns (uint winnerId, string memory winnerName, uint winnerVoteCount) {
        uint highest = 0;
        uint winningCandidate = 0;

        for (uint i = 0; i < candidates.length; i++) {
            if (candidates[i].voteCount > highest) {
                highest = candidates[i].voteCount;
                winningCandidate = i;
            }
        }

        Candidate storage winner = candidates[winningCandidate];
        return (winner.id, winner.name, winner.voteCount);
    }
}
