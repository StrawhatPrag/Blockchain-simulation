# Blockchain Simulation in Python

## Overview

This project is a **simple Blockchain simulation implemented in Python**.
It demonstrates the core concepts of blockchain technology such as:

* Blocks
* Hashing using SHA-256
* Proof of Work (PoW)
* Transaction storage
* Mining new blocks
* Chain validation

The program runs as a **command-line interface (CLI)** where users can add transactions, mine blocks, and view the blockchain.

---

## Features

* Create a **Genesis Block** to start the blockchain.
* Add **transactions** to a pool of unconfirmed transactions.
* Perform **Proof of Work mining** with adjustable difficulty.
* Store transactions in blocks.
* Validate blocks before adding them to the chain.
* Display the entire blockchain.

---

## Technologies Used

* **Python**
* `hashlib` – for SHA-256 hashing
* `json` – for serializing block data
* `time` – for timestamps

---

## Project Structure

```
blockchain_simulation.py
README.md
```

---

## How the Program Works

### 1. Block Creation

Each block contains:

* `index` – position in the blockchain
* `transactions` – list of transactions
* `timestamp` – time of block creation
* `prev_hash` – hash of the previous block
* `nonce` – number used for mining
* `hash` – SHA-256 hash of the block

### 2. Hash Generation

The block hash is generated using **SHA-256** on the block's contents.

### 3. Proof of Work

Mining requires finding a hash that starts with a number of leading zeros defined by the **difficulty level**.

Example difficulty:

```
difficulty = 4
```

Example valid hash:

```
0000a8f1c4b7d89...
```

### 4. Mining Process

1. Transactions are added to the **unconfirmed transaction pool**.
2. When mining starts:

   * A new block is created
   * The program searches for a valid nonce
   * Once found, the block is added to the blockchain.

---

## Menu Options

When running the program, the user will see the following menu:

```
******BLOCKCHAIN SIMULATION*******
1. Add Transaction
2. Mine Block
3. Display all blocks
4. Exit
```

### 1. Add Transaction

User enters:

* Sender name
* Receiver name
* Amount

The transaction is stored until mined.

### 2. Mine Block

Creates a new block containing pending transactions and performs **Proof of Work**.

### 3. Display Blocks

Displays all blocks currently in the blockchain.

### 4. Exit

Terminates the program.

---

## Example Transaction

```
Sender: Alice
Receiver: Bob
Amount: 100
```

Stored as:

```
{
 "Sender": "Alice",
 "Receiver": "Bob",
 "Amount": 100
}
```

---

## Example Output

```
******** BLOCKCHAIN ********
{'index': 0, 'transactions': [], 'timestamp': 1710000000.0, 'prev_hash': '0', 'nonce': 0, 'hash': 'abc123...'}
{'index': 1, 'transactions': [{'Sender':'Alice','Receiver':'Bob','Amount':100}], 'timestamp': 1710000100.0, 'prev_hash': 'abc123...', 'nonce': 45231, 'hash': '0000d92f...'}
***************************
```

---

## Educational Purpose

This project is designed for **learning and demonstration purposes** to understand how blockchain works internally.

It simplifies many real-world blockchain features such as:

* networking
* distributed consensus
* smart contracts
* peer nodes

---

## Future Improvements

Possible enhancements include:

* Implementing **blockchain validation**
* Adding **digital signatures**
* Creating a **web interface**
* Implementing **peer-to-peer nodes**
* Storing the blockchain in a **database**

---

## Author

Pragadheesh Chandramohan

---
