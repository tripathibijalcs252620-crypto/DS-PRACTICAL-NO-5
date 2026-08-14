import tkinter as tk
from tkinter import messagebox
import networkx as nx
import matplotlib.pyplot as plt
from collections import defaultdict


class Graph:
    def __init__(self):
        self.graph = defaultdict(list)

    def add_vertex(self, vertex):
        self.graph[vertex] = []

    def add_edge(self, v1, v2):
        self.graph[v1].append(v2)
        self.graph[v2].append(v1)

    def dfs_tree(self, start):
        visited = set()
        tree = defaultdict(list)

        def dfs(vertex):
            visited.add(vertex)

            for neighbor in self.graph[vertex]:
                if neighbor not in visited:
                    tree[vertex].append(neighbor)
                    dfs(neighbor)

        dfs(start)
        return tree

g = Graph()

for v in ["A", "B", "C", "D", "E", "F"]:
    g.add_vertex(v)

g.add_edge("A", "B")
g.add_edge("A", "C")
g.add_edge("B", "D")
g.add_edge("B", "E")
g.add_edge("C", "F")

def run_dfs():
    start = entry.get().upper().strip()

    if start not in g.graph:
        messagebox.showerror(
            "Error",
            "Enter A, B, C, D, E or F"
        )
        return

    tree = g.dfs_tree(start)

    output.delete("1.0", tk.END)

    output.insert(tk.END, "DEPTH FIRST SEARCH TREE\n")
    output.insert(tk.END, "========================\n\n")
    output.insert(tk.END, "Starting Vertex: " + start + "\n\n")

    for vertex, children in tree.items():
        if children:
            output.insert(
                tk.END,
                f"{vertex} -> {', '.join(children)}\n"
            )
        else:
            output.insert(
                tk.END,
                f"{vertex} -> No Children\n"
            )


def show_graph():
    output.delete("1.0", tk.END)

    output.insert(tk.END, "ORIGINAL GRAPH\n")
    output.insert(tk.END, "==============\n\n")

    for vertex, edges in g.graph.items():
        output.insert(
            tk.END,
            f"{vertex} : {edges}\n"
        )

def visualize():
    start = entry.get().upper().strip()

    if start not in g.graph:
        messagebox.showerror(
            "Error",
            "Enter a valid starting vertex"
        )
        return

    tree = g.dfs_tree(start)

    G = nx.Graph()

    for vertex in g.graph:
        for neighbor in g.graph[vertex]:
            G.add_edge(vertex, neighbor)

    T = nx.DiGraph()

    for vertex, children in tree.items():
        for child in children:
            T.add_edge(vertex, child)

    plt.figure(figsize=(10, 5))

    plt.subplot(1, 2, 1)

    pos = nx.spring_layout(G, seed=42)

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_color="lightblue",
        node_size=1000,
        font_size=14,
        font_weight="bold"
    )

    plt.title("Original Graph")

    plt.subplot(1, 2, 2)

    pos2 = nx.spring_layout(T, seed=42)

    nx.draw(
        T,
        pos2,
        with_labels=True,
        node_color="lightgreen",
        node_size=1000,
        font_size=14,
        font_weight="bold",
        arrows=True
    )

    plt.title("DFS Tree")

    plt.tight_layout()
    plt.show()

def clear():
    entry.delete(0, tk.END)
    entry.insert(0, "A")
    output.delete("1.0", tk.END)

root = tk.Tk()
root.title("DFS Tree")
root.geometry("600x520")
root.resizable(False, False)

tk.Label(
    root,
    text="DEPTH-FIRST SEARCH TREE",
    font=("Arial", 20, "bold")
).pack(pady=18)

tk.Label(
    root,
    text="Graph Traversal using DFS",
    font=("Arial", 12)
).pack()


input_frame = tk.Frame(root)
input_frame.pack(pady=20)

tk.Label(
    input_frame,
    text="Starting Vertex:",
    font=("Arial", 12, "bold")
).pack(side=tk.LEFT, padx=8)

entry = tk.Entry(
    input_frame,
    width=8,
    font=("Arial", 12),
    justify="center"
)
entry.pack(side=tk.LEFT)

entry.insert(0, "A")

button_frame = tk.Frame(root)
button_frame.pack(pady=8)

tk.Button(
    button_frame,
    text="Run DFS",
    width=12,
    command=run_dfs
).pack(side=tk.LEFT, padx=5)

tk.Button(
    button_frame,
    text="Show Graph",
    width=12,
    command=show_graph
).pack(side=tk.LEFT, padx=5)

tk.Button(
    button_frame,
    text="Visualize",
    width=12,
    command=visualize
).pack(side=tk.LEFT, padx=5)

tk.Button(
    button_frame,
    text="Clear",
    width=12,
    command=clear
).pack(side=tk.LEFT, padx=5)

tk.Label(
    root,
    text="Output",
    font=("Arial", 14, "bold")
).pack(pady=12)

output = tk.Text(
    root,
    width=60,
    height=16,
    font=("Courier New", 11)
)
output.pack()


root.mainloop()
