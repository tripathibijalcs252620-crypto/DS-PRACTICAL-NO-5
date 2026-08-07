import tkinter as tk
from tkinter import simpledialog
import heapq

class AVLNode:
    def __init__(self, key):
        self.key = key
        self.height = 1
        self.left = None
        self.right = None


class AVLTree:

    def insert(self, root, key):
        if root is None:
            return AVLNode(key)

        if key < root.key:
            root.left = self.insert(root.left, key)
        else:
            root.right = self.insert(root.right, key)

        root.height = 1 + max(self.height(root.left),
                              self.height(root.right))

        balance = self.balance(root)

        if balance > 1 and key < root.left.key:
            return self.right_rotate(root)

        if balance < -1 and key > root.right.key:
            return self.left_rotate(root)

        if balance > 1 and key > root.left.key:
            root.left = self.left_rotate(root.left)
            return self.right_rotate(root)

        if balance < -1 and key < root.right.key:
            root.right = self.right_rotate(root.right)
            return self.left_rotate(root)

        return root

    def height(self, root):
        if root is None:
            return 0
        return root.height

    def balance(self, root):
        if root is None:
            return 0
        return self.height(root.left) - self.height(root.right)

    def left_rotate(self, z):
        y = z.right
        t = y.left

        y.left = z
        z.right = t

        z.height = 1 + max(self.height(z.left), self.height(z.right))
        y.height = 1 + max(self.height(y.left), self.height(y.right))

        return y

    def right_rotate(self, z):
        y = z.left
        t = y.right

        y.right = z
        z.left = t

        z.height = 1 + max(self.height(z.left), self.height(z.right))
        y.height = 1 + max(self.height(y.left), self.height(y.right))

        return y

    def preorder(self, root):
        if root is None:
            return []
        return [root.key] + self.preorder(root.left) + self.preorder(root.right)


avl = AVLTree()
root = None


def insert_avl():
    global root
    value = simpledialog.askinteger("AVL", "Enter Number")
    if value is not None:
        root = avl.insert(root, value)
        output.insert(tk.END, f"Inserted {value}\n")


def show_avl():
    output.insert(tk.END, "AVL Preorder : ")
    output.insert(tk.END, " ".join(map(str, avl.preorder(root))) + "\n")


def min_heap():
    data = [9, 5, 6, 2, 3]
    heapq.heapify(data)
    output.insert(tk.END, f"Min Heap : {data}\n")


def max_heap():
    data = [9, 5, 6, 2, 3]
    h = [-x for x in data]
    heapq.heapify(h)
    output.insert(tk.END, f"Max Heap : {[-x for x in h]}\n")


def priority_queue():
    pq = []
    heapq.heappush(pq, (2, "Backup Database"))
    heapq.heappush(pq, (1, "Emergency Patient"))
    heapq.heappush(pq, (3, "Run Diagnostics"))

    output.insert(tk.END, "Priority Queue:\n")
    while pq:
        p, t = heapq.heappop(pq)
        output.insert(tk.END, f"{p} -> {t}\n")




win = tk.Tk()
win.title("AVL & Heap")
win.geometry("420x320")

tk.Button(win, text="Insert AVL", width=15, command=insert_avl).pack(pady=3)

tk.Button(win, text="Show AVL", width=15, command=show_avl).pack(pady=3)

tk.Button(win, text="Min Heap", width=15, command=min_heap).pack(pady=3)

tk.Button(win, text="Max Heap", width=15, command=max_heap).pack(pady=3)

tk.Button(win, text="Priority Queue", width=15, command=priority_queue).pack(pady=3)

output = tk.Text(win, height=10, width=45)
output.pack(pady=5)

win.mainloop()
