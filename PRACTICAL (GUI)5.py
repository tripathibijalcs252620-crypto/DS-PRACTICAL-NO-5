import tkinter as tk


class Queue:
    def __init__(self, max_size):
        self.queue = []
        self.max_size = max_size

    def is_empty(self):
        return len(self.queue) == 0

    def is_full(self):
        return len(self.queue) == self.max_size

    def enqueue(self, item):
        if self.is_full():
            return "Queue is Full!"
        self.queue.append(item)
        return f"{item} Enqueued Successfully."

    def dequeue(self):
        if self.is_empty():
            return "Queue is Empty!"
        return f"Dequeued: {self.queue.pop(0)}"

    def peek(self):
        if self.is_empty():
            return "Queue is Empty!"
        return f"Front Element: {self.queue[0]}"

    def traverse(self):
        if self.is_empty():
            return "Queue is Empty!"
        return " <- ".join(self.queue)

    def clear(self):
        self.queue.clear()
        return "Queue Cleared."


# ---------------- GUI ---------------- #

def create_queue():
    global q
    try:
        size = int(size_entry.get())
        q = Queue(size)
        output.config(text=f"Queue of size {size} created.")
        update_queue()
    except:
        output.config(text="Enter a valid size.")


def enqueue():
    if q is None:
        output.config(text="Create Queue First.")
        return

    item = item_entry.get()

    if item == "":
        output.config(text="Enter an Item.")
        return

    output.config(text=q.enqueue(item))
    item_entry.delete(0, tk.END)
    update_queue()


def dequeue():
    if q is None:
        output.config(text="Create Queue First.")
        return

    output.config(text=q.dequeue())
    update_queue()


def peek():
    if q is None:
        output.config(text="Create Queue First.")
        return

    output.config(text=q.peek())


def traverse():
    if q is None:
        output.config(text="Create Queue First.")
        return

    output.config(text="Queue : " + q.traverse())


def isempty():
    if q is None:
        output.config(text="Create Queue First.")
        return

    output.config(text="Queue is Empty" if q.is_empty() else "Queue is Not Empty")


def isfull():
    if q is None:
        output.config(text="Create Queue First.")
        return

    output.config(text="Queue is Full" if q.is_full() else "Queue is Not Full")


def clear_queue():
    if q is None:
        output.config(text="Create Queue First.")
        return

    output.config(text=q.clear())
    update_queue()


def update_queue():
    if q is None:
        queue_label.config(text="Current Queue : ")
    else:
        queue_label.config(text="Current Queue : " + q.traverse())


q = None

root = tk.Tk()
root.title("Queue Operations")
root.geometry("600x500")

title = tk.Label(root, text="QUEUE OPERATIONS", font=("Arial", 18, "bold"))
title.pack(pady=10)

tk.Label(root, text="Queue Size").pack()

size_entry = tk.Entry(root, width=20)
size_entry.pack()

tk.Button(root, text="Create Queue", command=create_queue, width=20).pack(pady=5)

tk.Label(root, text="Enter Item").pack()

item_entry = tk.Entry(root, width=20)
item_entry.pack()

tk.Button(root, text="Enqueue", width=20, command=enqueue).pack(pady=3)
tk.Button(root, text="Dequeue", width=20, command=dequeue).pack(pady=3)
tk.Button(root, text="Peek", width=20, command=peek).pack(pady=3)
tk.Button(root, text="Traverse", width=20, command=traverse).pack(pady=3)
tk.Button(root, text="Display Queue", width=20, command=update_queue).pack(pady=3)
tk.Button(root, text="Is Empty?", width=20, command=isempty).pack(pady=3)
tk.Button(root, text="Is Full?", width=20, command=isfull).pack(pady=3)
tk.Button(root, text="Clear Queue", width=20, command=clear_queue).pack(pady=3)

queue_label = tk.Label(root, text="Current Queue : ", font=("Arial", 12, "bold"))
queue_label.pack(pady=10)

output = tk.Label(root, text="", fg="blue", font=("Arial", 12))
output.pack(pady=10)

root.mainloop()
