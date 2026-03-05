import hashlib
import json
import time

class Block:
    def __init__(self,index,transactions,timestamp,prev_hash,nonce=0):
        
        self.index=index
        self.transactions=transactions
        self.timestamp=timestamp
        self.prev_hash=prev_hash
        self.nonce=nonce
        self.hash=self.calc_hash()

    def calc_hash(self):
        block_string=json.dumps(self.__dict__,sort_keys=True).encode()
        sha=hashlib.sha256(block_string)
        return sha.hexdigest()
    
class Blockchain:
    difficulty=4
    def __init__(self):
        self.chain=[self.create_genesis_block()]
        self.unconfirmed_transactions=[]

    def create_genesis_block(self):
        return Block(0,[],time.time(),'0')

    def PoW(self,block):
        block.nonce=0
        hash_value=block.calc_hash()
        while not hash_value.startswith('0'*self.difficulty):
            block.nonce+=1
            hash_value=block.calc_hash()
        return hash_value

    def is_valid(self,block,hash_value):
        return hash_value.startswith('0'*self.difficulty) and hash_value==block.calc_hash()

    def add_transaction(self,transaction):
        self.unconfirmed_transactions.append(transaction)
        print('\nTransaction added yet to be confirmed')

    def add_block(self,block,proof):
        prev_hash=self.chain[-1].hash
        if prev_hash!=block.prev_hash or not self.is_valid(block,proof):
            return False
        block.hash=proof
        self.chain.append(block)
        return True

    def mine(self):
        if not self.unconfirmed_transactions:
            print('\nNo transactions present to mine')
            return False
        last_block=self.chain[-1]
        new_block=Block(last_block.index+1,self.unconfirmed_transactions,time.time(),last_block.hash)

        print('\nMining block...')
        Pow=self.PoW(new_block)
        self.add_block(new_block,Pow)
        self.unconfirmed_transactions.clear()
        print('Block Mined successfully')
        return new_block.index

    def Display(self):
        print('*'*8,'BLOCKCHAIN','*'*8)
        for block in self.chain:
            print(block.__dict__)
        print('*'*27)

if __name__=='__main__':
    blockchain=Blockchain()
    while True:
        choice=int(input("\n******BLOCKCHAIN SIMULATION*******\n1.Add Transaction\n2.Mine Block\n3.Display all blocks\n4.Exit\nEnter your choice:"))
        if choice==1:
            sender=input("Enter the name of sender:")
            receiver=input('Enter the name of receiver:')
            amnt=int(input('Enter the amount:'))
            data=dict(Sender=sender,Receiver=receiver,Amount=amnt)
            blockchain.add_transaction(data)
            cont=input("\n\nPress enter to continue....")
        elif choice==2:
            blockchain.mine()
            cont=input("\n\nPress enter to continue....")
        elif choice==3:
            blockchain.Display()
            cont=input("\n\nPress enter to continue....")
        elif choice==4:
            break
        else:
            print("Invalid input")