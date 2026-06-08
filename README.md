# ⛓️ Blockchain in Python 3

A simple educational blockchain implementation built with Python 3.

## 📖 Overview

This project demonstrates the core concepts behind blockchain technology, including:

- Cryptographically linked blocks
- Data integrity and immutability
- Proof of Work (PoW)
- Chain validation
- Block mining
- Transaction management

The goal is to provide a clear and beginner-friendly implementation for learning how blockchains work internally.

---

## ✨ Features

- Genesis block creation
- Add new blocks to the chain
- SHA-256 hashing
- Proof of Work consensus mechanism
- Blockchain integrity validation
- Transaction handling
- Easy-to-understand and extensible codebase

---

## 📋 Requirements

- Python 3.8 or later

Check your Python version:

```bash
python3 --version
```

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/your-username/python-blockchain.git
cd python-blockchain
```

Create a virtual environment (optional but recommended):

```bash
python3 -m venv venv
```

Activate the environment:

### Linux / macOS

```bash
source venv/bin/activate
```

### Windows

```bash
venv\Scripts\activate
```

---

## ▶️ Usage

Run the application:

```bash
python3 main.py
```

Example output:

```text
Genesis block created
New block mined
Hash: 0000a6d7f5...
Blockchain is valid
```

---

## 📂 Project Structure

```text
python-blockchain/
│
├── transactions.py
├── block.py
├── hashing_sha256.py
├── generating_block_hashes.py
├── creating_blockchain_class.py
├── blocks_to_blockchain.py
├── check_broken_chain.py
├── hack_the_chain.py
├── nonce_proof_of_work.py
├── implementing_proof_of_work.py
├── adding_blocks_to_chain.py
├── blockchain_summary.py
├── requirements.txt
└── README.md
```

### block.py

Defines the structure of a block:

- Index
- Timestamp
- Transactions
- Previous hash
- Nonce
- Current hash

### blockchain.py

Handles:

- Blockchain creation
- Mining process
- Validation
- Adding new blocks

### transaction.py

Defines the transaction model.

### main.py

Application entry point.

---

## 🔒 Proof of Work

The blockchain uses a simplified Proof of Work algorithm.

Example:

```python
while hash[:difficulty] != "0" * difficulty:
    nonce += 1
```

Mining continues until a valid hash satisfying the difficulty requirement is found.

---

## 🔐 Cryptographic Hashing

SHA-256 is used to generate block hashes:

```python
hashlib.sha256(data.encode()).hexdigest()
```

Hashing ensures that any modification to a block immediately changes its hash, making tampering detectable.

---

## 🧱 How the Blockchain Works

1. A transaction is created.
2. The transaction is added to a pool of pending transactions.
3. A miner generates a new block.
4. Proof of Work is performed.
5. The block is added to the chain.
6. All blocks remain linked through cryptographic hashes.

---

## 🧪 Example

```python
from blockchain import Blockchain

blockchain = Blockchain()

blockchain.add_transaction(
    sender="Alice",
    receiver="Bob",
    amount=10
)

blockchain.mine_pending_transactions()

print(blockchain.is_chain_valid())
```

Output:

```python
True
```

---

## 🔮 Future Improvements

Potential enhancements include:

- REST API with Flask or FastAPI
- Digital signatures
- Cryptocurrency wallet support
- Peer-to-peer networking
- Distributed consensus mechanisms
- Smart contracts
- Database persistence
- Web dashboard
- Docker support
- Unit and integration testing

---

## 🤝 Contributing

Contributions are welcome.

To contribute:

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push the branch
5. Open a Pull Request

---

## 📜 License

This project is released under the MIT License.

---

## ⚠️ Disclaimer

This project is intended for educational purposes only.

It is **not** production-ready and should not be used to manage real cryptocurrencies, financial transactions, or sensitive data without significant security improvements.