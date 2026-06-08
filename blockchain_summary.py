from blockchain import Blockchain

block_one_transactions = {"sender":"Alice", "receiver": "Bob", "amount":"50"}
block_two_transactions = {"sender": "Bob", "receiver":"Cole", "amount":"25"}
block_three_transactions = {"sender":"Alice", "receiver":"Cole", "amount":"35"}
fake_transactions = {"sender": "Bob", "receiver":"Cole, Alice", "amount":"25"}

# create variable
local_blockchain = Blockchain()
# add F .print_block()
local_blockchain.print_blocks()

#creating blocks

# F add_block
local_blockchain.add_block(block_one_transactions)
local_blockchain.add_block(block_two_transactions)
local_blockchain.add_block(block_three_transactions)
# F print
local_blockchain.print_blocks()

# Proof Valid Blockchain
local_blockchain.chain[2].transactions = fake_transactions
local_blockchain.validate_chain()

