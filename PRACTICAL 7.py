import heapq
from collections import Counter
import time
import sys

class Node:
def **init**(self, char=None, freq=None):
self.char = char
self.freq = freq
self.left = None
self.right = None

```
def __lt__(self, other):
    return self.freq < other.freq
```

def build\_huffman\_tree(frequencies):
heap = [Node(char, freq) for char, freq in frequencies.items()]
heapq.heapify(heap)

```
while len(heap) > 1:
    left = heapq.heappop(heap)
    right = heapq.heappop(heap)

    merged = Node(freq=left.freq + right.freq)
    merged.left = left
    merged.right = right

    heapq.heappush(heap, merged)

    print(f"Merging nodes: {left.char} ({left.freq}) and {right.char} ({right.freq})")
    time.sleep(0.5)

return heap[0]
```

def generate\_codes(node, prefix="", codebook=None):
if codebook is None:
codebook = {}

```
if node:
    if node.char is not None:
        codebook[node.char] = prefix
        print(f"Assigning code to character '{node.char}': {prefix}")
        time.sleep(0.3)

    generate_codes(node.left, prefix + "0", codebook)
    generate_codes(node.right, prefix + "1", codebook)

return codebook
```

def huffman\_encoding(data):
if not data:
return "", {}

```
frequencies = Counter(data)
print("\nCharacter Frequencies:")
print(dict(frequencies))

root = build_huffman_tree(frequencies)
codebook = generate_codes(root)

encoded_data = "".join(codebook[ch] for ch in data)

print("\nEncoded Data:")
print(encoded_data)

return encoded_data, codebook
```

def huffman\_decoding(encoded\_data, codebook):
reverse\_codebook = {v: k for k, v in codebook.items()}

```
decoded_data = ""
current_code = ""

for bit in encoded_data:
    current_code += bit

    if current_code in reverse_codebook:
        print(f"Decoding: {current_code} -> {reverse_codebook[current_code]}")
        decoded_data += reverse_codebook[current_code]
        current_code = ""
        time.sleep(0.2)

return decoded_data
```

def animate\_text(text):
for char in text:
sys.stdout.write(char)
sys.stdout.flush()
time.sleep(0.03)
print()

def main():
animate\_text("======================================")
animate\_text("     HUFFMAN CODING APPLICATION")
animate\_text("======================================")

```
data = input("\nEnter the text to encode: ")

print("\nStarting Huffman Encoding...\n")
encoded_data, codebook = huffman_encoding(data)

print("\nEncoding Completed!")

print("\nCodebook:")
for char, code in codebook.items():
    print(f"'{char}' : {code}")

print("\nStarting Huffman Decoding...\n")
decoded_data = huffman_decoding(encoded_data, codebook)

print("\nDecoding Completed!")

print("\nOriginal Data :", data)
print("Encoded Data  :", encoded_data)
print("Decoded Data  :", decoded_data)

if data == decoded_data:
    print("\nSUCCESS: Original and decoded data match!")
else:
    print("\nERROR: Original and decoded data do not match!")
```

if **name** == "**main**":
main() DONT REMOVE COLOUR AND ALL 
