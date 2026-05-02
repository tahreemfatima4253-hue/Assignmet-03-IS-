import hashlib
import time

class Block:
    def __init__(self, index, data, previous_hash):
        self.index = index
        self.data = data
        self.previous_hash = previous_hash
        self.timestamp = time.ctime()
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        # Combines block data into a single string to hash
        content = str(self.index) + self.data + self.previous_hash + self.timestamp
        return hashlib.sha256(content.encode()).hexdigest()

# 1. Create the Chain
blockchain = [Block(0, "Genesis Block", "0")]

# 2. Add 4 Blocks
for i in range(1, 5):
    new_block = Block(i, f"Transaction Data {i}", blockchain[-1].hash)
    blockchain.append(new_block)

# 3. Display the Chain
for b in blockchain:
    print(f"Block {b.index} | Hash: {b.hash[:20]}... | Prev: {b.previous_hash[:20]}...")

# 4. Demonstrate Tampering
print("\n--- Tampering Demonstration ---")
print(f"Original Chain Valid: {blockchain[2].hash == blockchain[2].calculate_hash()}")

blockchain[1].data = "HACKED DATA" # Change data in Block 1
print(f"Is Block 1 valid after change? {blockchain[1].hash == blockchain[1].calculate_hash()}")
print("Because the hash changed, the 'previous_hash' in Block 2 no longer matches!")