import tkinter as tk
from tkinter import messagebox


class PriorityQueue:
    def __init__(self, capacity):
        self.queue = []
        self.capacity = capacity

    def is_empty(self):
        return len(self.queue) == 0

    def is_full(self):
        return len(self.queue) >= self.capacity

    def enqueue(self, item, priority):
        if self.is_full():
            return False
        self.queue.append((item, priority))
        self.queue.sort(key=lambda x: x[1])
        return True

    def dequeue(self):
        if self.is_empty():
            return None
        return self.queue.pop(0)

    def ascending(self):
        return sorted(self.queue, key=lambda x: x[1])

    def descending(self):
        return sorted(self.queue, key=lambda x: x[1], reverse=True)




root = tk.Tk()
root.title("Priority Queue Using Tkinter")
root.geometry("650x550")
root.resizable(False, False)

pq = None


def create_queue():
    global pq
    try:
        capacity = int(capacity_entry.get())
        if capacity <= 0:
            raise ValueError
        pq = PriorityQueue(capacity)
        output.delete(1.0, tk.END)
        output.insert(tk.END, f"Priority Queue created with capacity {capacity}\n")
    except ValueError:
        messagebox.showerror("Error", "Enter a valid capacity.")


def enqueue():
    if pq is None:
        messagebox.showwarning("Warning", "Create the queue first.")
        return

    item = item_entry.get()

    try:
        priority = int(priority_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Priority must be an integer.")
        return

    if pq.enqueue(item, priority):
        output.insert(tk.END, f"Enqueued: {item} (Priority {priority})\n")
    else:
        messagebox.showerror("Error", "Priority Queue is Full!")

    item_entry.delete(0, tk.END)
    priority_entry.delete(0, tk.END)


def dequeue():
    if pq is None:
        return

    item = pq.dequeue()

    if item:
        output.insert(tk.END, f"Dequeued: {item[0]}\n")
    else:
        messagebox.showerror("Error", "Priority Queue is Empty!")


def traverse():
    output.delete(1.0, tk.END)

    if pq is None or pq.is_empty():
        output.insert(tk.END, "Priority Queue is Empty.\n")
        return

    output.insert(tk.END, "Priority Queue:\n\n")

    for item, p in pq.queue:
        output.insert(tk.END, f"Item: {item}    Priority: {p}\n")


def check_empty():
    if pq is None:
        return

    messagebox.showinfo("Status",
                        "Priority Queue is Empty"
                        if pq.is_empty()
                        else "Priority Queue is Not Empty")


def check_full():
    if pq is None:
        return

    messagebox.showinfo("Status",
                        "Priority Queue is Full"
                        if pq.is_full()
                        else "Priority Queue is Not Full")


def show_ascending():
    output.delete(1.0, tk.END)

    if pq is None or pq.is_empty():
        output.insert(tk.END, "Priority Queue is Empty.\n")
        return

    output.insert(tk.END, "Ascending Order:\n\n")

    for item, p in pq.ascending():
        output.insert(tk.END, f"Item: {item}    Priority: {p}\n")


def show_descending():
    output.delete(1.0, tk.END)

    if pq is None or pq.is_empty():
        output.insert(tk.END, "Priority Queue is Empty.\n")
        return

    output.insert(tk.END, "Descending Order:\n\n")

    for item, p in pq.descending():
        output.insert(tk.END, f"Item: {item}    Priority: {p}\n")

title = tk.Label(root,
                 text="PRIORITY QUEUE USING TKINTER",
                 font=("Arial", 18, "bold"))
title.pack(pady=10)

frame1 = tk.Frame(root)
frame1.pack()

tk.Label(frame1, text="Maximum Capacity:").grid(row=0, column=0, padx=5, pady=5)

capacity_entry = tk.Entry(frame1, width=10)
capacity_entry.grid(row=0, column=1)

tk.Button(frame1,
          text="Create Queue",
          bg="lightblue",
          command=create_queue).grid(row=0, column=2, padx=10)

frame2 = tk.Frame(root)
frame2.pack(pady=15)

tk.Label(frame2, text="Item:").grid(row=0, column=0, padx=5)

item_entry = tk.Entry(frame2, width=20)
item_entry.grid(row=0, column=1)

tk.Label(frame2, text="Priority:").grid(row=0, column=2, padx=5)

priority_entry = tk.Entry(frame2, width=10)
priority_entry.grid(row=0, column=3)

frame3 = tk.Frame(root)
frame3.pack(pady=10)

tk.Button(frame3, text="Enqueue", width=12, command=enqueue).grid(row=0, column=0, padx=5)
tk.Button(frame3, text="Dequeue", width=12, command=dequeue).grid(row=0, column=1, padx=5)
tk.Button(frame3, text="Traverse", width=12, command=traverse).grid(row=0, column=2, padx=5)

frame4 = tk.Frame(root)
frame4.pack(pady=10)

tk.Button(frame4, text="Check Empty", width=15, command=check_empty).grid(row=0, column=0, padx=5)
tk.Button(frame4, text="Check Full", width=15, command=check_full).grid(row=0, column=1, padx=5)

frame5 = tk.Frame(root)
frame5.pack(pady=10)

tk.Button(frame5, text="Ascending", width=15, command=show_ascending).grid(row=0, column=0, padx=5)
tk.Button(frame5, text="Descending", width=15, command=show_descending).grid(row=0, column=1, padx=5)

tk.Label(root, text="Output:", font=("Arial", 12, "bold")).pack()

output = tk.Text(root, width=70, height=12)
output.pack(pady=5)

root.mainloop()
