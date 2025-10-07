# 🗳️ Ballot System Smart Contract

A decentralized voting system built with **Solidity** and deployed using **Brownie** on the **Sepolia Testnet**.  
This project demonstrates how blockchain can ensure **transparent, tamper-proof, and verifiable elections** using smart contracts.

---

## 🚀 Features

- ✅ **Voter Registration** – Only registered voters can vote.
- 🗳️ **Single Vote Guarantee** – Each voter can vote **only once**.
- 📢 **Event Emission** – An event is emitted whenever someone votes.
- 🏆 **Winner Retrieval** – Anyone can view the **current winning proposal** or candidate.

---

## 🧠 Smart Contract Overview

The `BallotSystem.sol` contract manages:
- A list of registered voters
- A mapping of votes to candidates
- Real-time vote counting
- A function to determine the winner based on vote count

---

## 🧰 Tech Stack

- **Language:** Solidity `^0.8.x`
- **Framework:** Brownie (Python-based Ethereum framework)
- **Network:** Sepolia Testnet
- **Wallet:** MetaMask
- **Compiler:** `solc`
- **IDE:** Remix IDE / VS Code

---

## ⚙️ How to Deploy

### 1️⃣ Clone the repository
```bash
git clone https://github.com/nwafor1chisom/ballot_system.git
cd ballot_system
