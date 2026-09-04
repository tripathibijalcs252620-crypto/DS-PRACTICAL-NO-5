import tkinter as tk

SIZE = 10

hash_table = [None] * SIZE

def hash_function(key):
    return key % SIZE


def insert():
    try:
        key = int(key_entry.get())
        value = value_entry.get()

        index = hash_function(key)

        hash_table[index] = value

        result_label.config(
            text=f"Inserted '{value}' at Index {index}"
        )

        key_entry.delete(0, tk.END)
        value_entry.delete(0, tk.END)

    except ValueError:
        result_label.config(text="Please enter a valid integer key!")


def delete():
    try:
        key = int(key_entry.get())

        index = hash_function(key)

        if hash_table[index] is not None:
            deleted_value = hash_table[index]
            hash_table[index] = None

            result_label.config(
                text=f"Deleted '{deleted_value}' from Index {index}"
            )
        else:
            result_label.config(text="Key not found!")

        key_entry.delete(0, tk.END)

    except ValueError:
        result_label.config(text="Please enter a valid integer key!")


def traverse():

    output = "HASH TABLE\n\n"

    for i in range(SIZE):
        output += f"Index {i}  →  {hash_table[i]}\n"

    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, output)


root = tk.Tk()

root.title("Hash Table Operations")
root.geometry("500x550")


title_label = tk.Label(
    root,
    text="HASH TABLE GUI",
    font=("Arial", 18, "bold")
)

title_label.pack(pady=15)


key_label = tk.Label(
    root,
    text="Enter Key:",
    font=("Arial", 12)
)

key_label.pack()

key_entry = tk.Entry(
    root,
    font=("Arial", 12)
)

key_entry.pack(pady=5)


value_label = tk.Label(
    root,
    text="Enter Value:",
    font=("Arial", 12)
)

value_label.pack()

value_entry = tk.Entry(
    root,
    font=("Arial", 12)
)

value_entry.pack(pady=5)


button_frame = tk.Frame(root)

button_frame.pack(pady=15)


insert_button = tk.Button(
    button_frame,
    text="INSERT",
    command=insert,
    width=12
)

insert_button.grid(row=0, column=0, padx=5)


delete_button = tk.Button(
    button_frame,
    text="DELETE",
    command=delete,
    width=12
)

delete_button.grid(row=0, column=1, padx=5)


traverse_button = tk.Button(
    root,
    text="TRAVERSE HASH TABLE",
    command=traverse,
    width=25
)

traverse_button.pack(pady=5)


result_label = tk.Label(
    root,
    text="",
    font=("Arial", 11)
)

result_label.pack(pady=10)

output_text = tk.Text(
    root,
    width=40,
    height=15,
    font=("Arial", 11)
)

output_text.pack(pady=10)


root.mainloop()
