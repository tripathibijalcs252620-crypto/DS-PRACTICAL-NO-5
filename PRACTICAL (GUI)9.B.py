import tkinter as tk
from tkinter import messagebox


class Graph:
    def __init__(self):
        self.graph = {}

    def add_vertex(self, vertex):
        if vertex not in self.graph:
            self.graph[vertex] = []

    def add_edge(self, v1, v2):
        if v1 in self.graph and v2 in self.graph:
            self.graph[v1].append(v2)
            self.graph[v2].append(v1)

    def bfs_tree(self, start):
        visited = set()
        queue = [start]
        tree = {}

        visited.add(start)

        while queue:
            current = queue.pop(0)
            tree[current] = []

            for neighbor in self.graph[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    tree[current].append(neighbor)
                    queue.append(neighbor)

        return tree

    def display_graph(self):
        result = ""

        for vertex, edges in self.graph.items():
            result += f"{vertex} : {edges}\n"

        return result

g = Graph()

for vertex in ['A', 'B', 'C', 'D', 'E', 'F']:
    g.add_vertex(vertex)

g.add_edge('A', 'B')
g.add_edge('A', 'C')
g.add_edge('B', 'D')
g.add_edge('B', 'E')
g.add_edge('C', 'F')

def run_bfs():
    start = start_entry.get().upper().strip()

    if start == "":
        messagebox.showerror("Error", "Enter a starting vertex!")
        return

    if start not in g.graph:
        messagebox.showerror(
            "Error",
            "Invalid vertex! Use A, B, C, D, E or F."
        )
        return

    bfs_result = g.bfs_tree(start)

    output.delete("1.0", tk.END)

    output.insert(tk.END, "BREADTH-FIRST SEARCH TREE\n")
    output.insert(tk.END, "==========================\n\n")

    output.insert(tk.END, f"Starting Vertex: {start}\n\n")

    for vertex, children in bfs_result.items():
        if children:
            output.insert(
                tk.END,
                f"{vertex} -> {', '.join(children)}\n"
            )
        else:
            output.insert(tk.END, f"{vertex} -> No Children\n")

def show_graph():
    output.delete("1.0", tk.END)

    output.insert(tk.END, "GRAPH\n")
    output.insert(tk.END, "=====\n\n")

    output.insert(tk.END, g.display_graph())

def clear_output():
    start_entry.delete(0, tk.END)
    start_entry.insert(0, "A")
    output.delete("1.0", tk.END)

root = tk.Tk()
root.title("Breadth-First Tree")
root.geometry("650x600")
root.resizable(False, False)


title = tk.Label(
    root,
    text="BREADTH-FIRST TREE",
    font=("Arial", 24, "bold")
)
title.pack(pady=20)


subtitle = tk.Label(
    root,
    text="BFS Traversal using Graph",
    font=("Arial", 13)
)
subtitle.pack()


input_frame = tk.Frame(root)
input_frame.pack(pady=25)

tk.Label(
    input_frame,
    text="Starting Vertex:",
    font=("Arial", 13, "bold")
).pack(side=tk.LEFT, padx=10)


start_entry = tk.Entry(
    input_frame,
    width=10,
    font=("Arial", 13),
    justify="center"
)
start_entry.pack(side=tk.LEFT)

start_entry.insert(0, "A")

button_frame = tk.Frame(root)
button_frame.pack(pady=10)

tk.Button(
    button_frame,
    text="Run BFS",
    width=14,
    font=("Arial", 11, "bold"),
    command=run_bfs
).pack(side=tk.LEFT, padx=8)

tk.Button(
    button_frame,
    text="Show Graph",
    width=14,
    font=("Arial", 11, "bold"),
    command=show_graph
).pack(side=tk.LEFT, padx=8)

tk.Button(
    button_frame,
    text="Clear",
    width=14,
    font=("Arial", 11, "bold"),
    command=clear_output
).pack(side=tk.LEFT, padx=8)


tk.Label(
    root,
    text="Output",
    font=("Arial", 16, "bold")
).pack(pady=15)

output = tk.Text(
    root,
    width=65,
    height=18,
    font=("Courier New", 12)
)
output.pack(padx=20)


root.mainloop()
