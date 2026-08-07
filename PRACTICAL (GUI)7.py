import tkinter as tk
from tkinter import scrolledtext, messagebox
import heapq
from collections import Counter


class Node:
    def __init__(self, char=None, freq=None):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.freq < other.freq


def build_huffman_tree(frequencies):
    heap = [Node(char, freq) for char, freq in frequencies.items()]
    heapq.heapify(heap)

    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)

        merged = Node(freq=left.freq + right.freq)
        merged.left = left
        merged.right = right

        heapq.heappush(heap, merged)

    return heap[0]


def generate_codes(node, prefix="", codebook=None):
    if codebook is None:
        codebook = {}

    if node:
        if node.char is not None:
            codebook[node.char] = prefix if prefix else "0"

        generate_codes(node.left, prefix + "0", codebook)
        generate_codes(node.right, prefix + "1", codebook)

    return codebook


def huffman_encoding(data):
    frequencies = Counter(data)
    root = build_huffman_tree(frequencies)
    codebook = generate_codes(root)

    encoded_data = ''.join(codebook[ch] for ch in data)

    return encoded_data, codebook


def huffman_decoding(encoded_data, codebook):
    reverse = {v: k for k, v in codebook.items()}

    decoded = ""
    code = ""

    for bit in encoded_data:
        code += bit
        if code in reverse:
            decoded += reverse[code]
            code = ""

    return decoded


def encode_text():
    text = input_box.get("1.0", tk.END).strip()

    if not text:
        messagebox.showerror("Error", "Please enter some text.")
        return

    global encoded_data, codebook

    encoded_data, codebook = huffman_encoding(text)
    decoded_data = huffman_decoding(encoded_data, codebook)

    output_box.delete("1.0", tk.END)

    output_box.insert(tk.END, "Character Frequencies\n")
    output_box.insert(tk.END, str(dict(Counter(text))) + "\n\n")

    output_box.insert(tk.END, "Huffman Codebook\n")
    for ch, code in codebook.items():
        output_box.insert(tk.END, f"{repr(ch)} : {code}\n")

    output_box.insert(tk.END, "\nEncoded Data\n")
    output_box.insert(tk.END, encoded_data + "\n\n")

    output_box.insert(tk.END, "Decoded Data\n")
    output_box.insert(tk.END, decoded_data)


def clear_all():
    input_box.delete("1.0", tk.END)
    output_box.delete("1.0", tk.END)


root = tk.Tk()
root.title("Huffman Coding GUI")
root.geometry("800x650")
root.config(bg="#E8F0FE")

title = tk.Label(root,
                 text="HUFFMAN CODING APPLICATION",
                 font=("Arial", 20, "bold"),
                 bg="#1E88E5",
                 fg="white",
                 pady=10)
title.pack(fill="x")

tk.Label(root,
         text="Enter Text:",
         font=("Arial", 13, "bold"),
         bg="#E8F0FE").pack(pady=5)

input_box = scrolledtext.ScrolledText(root,
                                      width=80,
                                      height=6,
                                      font=("Consolas", 11))
input_box.pack(pady=5)

frame = tk.Frame(root, bg="#E8F0FE")
frame.pack()

encode_btn = tk.Button(frame,
                       text="Encode",
                       font=("Arial", 12, "bold"),
                       bg="green",
                       fg="white",
                       width=15,
                       command=encode_text)
encode_btn.grid(row=0, column=0, padx=15)

clear_btn = tk.Button(frame,
                      text="Clear",
                      font=("Arial", 12, "bold"),
                      bg="red",
                      fg="white",
                      width=15,
                      command=clear_all)
clear_btn.grid(row=0, column=1, padx=15)

tk.Label(root,
         text="Output:",
         font=("Arial", 13, "bold"),
         bg="#E8F0FE").pack(pady=5)

output_box = scrolledtext.ScrolledText(root,
                                       width=90,
                                       height=20,
                                       font=("Consolas", 11))
output_box.pack(pady=5)

root.mainloop()
