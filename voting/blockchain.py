import hashlib
import json
from time import time


class Block:
    def __init__(self, index, previous_hash, vote_data, timestamp=None):
        self.index = index
        self.timestamp = timestamp or time()
        self.vote_data = vote_data
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        block_string = json.dumps({
            "index": self.index,
            "timestamp": self.timestamp,
            "vote_data": self.vote_data,
            "previous_hash": self.previous_hash
        }, sort_keys=True).encode()

        return hashlib.sha256(block_string).hexdigest()


class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        return Block(0, "0", {"message": "Genesis Block"})

    def get_last_block(self):
        return self.chain[-1]

    def add_block(self, vote_data):
        last_block = self.get_last_block()
        new_block = Block(
            index=len(self.chain),
            previous_hash=last_block.hash,
            vote_data=vote_data
        )
        self.chain.append(new_block)

    def is_chain_valid(self):
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i - 1]

            if current.hash != current.calculate_hash():
                return False

            if current.previous_hash != previous.hash:
                return False

        return True


# IMPORTANT: Create blockchain object OUTSIDE class
blockchain = Blockchain()