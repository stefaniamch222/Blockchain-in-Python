from blockchain import Blockchain

new_transactions = [{'amount': '30', 'sender':'alice', 'receiver':'bob'},
               	{'amount': '55', 'sender':'bob', 'receiver':'alice'}]


my_blockchain = Blockchain ()

# adding blocks 

my_blockchain.add_block(new_transactions)
my_blockchain.print_blocks()

# creating fake transanction

my_blockchain.chain[1].transactions = 'fake_transactions'

# checking if the blockchain is still valid 
my_blockchain.validate_chain()

