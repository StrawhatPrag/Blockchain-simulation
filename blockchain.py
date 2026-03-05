import hashlib
class Block:
    def __init__(self,data,prev_hash):
        self.data=data
        self.prev_hash=prev_hash
        self.hash=self.calc_hash()

    def calc_hash(self):
        sha=hashlib.sha256()
        sha.update(self.data.encode('utf-8'))
        return sha.hexdigest()

class Blockchain:
    def __init__(self):
        self.chain=[self.create_genesis_block()]

    def create_genesis_block(self):
        return Block("Genesis Block",'0')

    def add_block(self,data):
        prev_hash=self.chain[-1]
        new_block=Block(data,prev_hash.hash)
        self.chain.append(new_block)
    
    def Display(self):
        for i in blockchain.chain:
            print("\ndata:",i.data)
            print('Prev Hash:',i.prev_hash)
            print('hash:',i.hash)

blockchain=Blockchain()

while True:
    choice=int(input("\n******BLOCKCHAIN SIMULATION*******\n1.Add Block\n2.Display all blocks\n3.Exit\nEnter your choice:"))
    if choice==1:
        data=input("Enter the data of block:")
        blockchain.add_block(data)
    elif choice==2:
        blockchain.Display()
    elif choice==3:
        break
    else:
        print("Invalid input")