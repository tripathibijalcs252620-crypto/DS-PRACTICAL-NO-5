
SIZE = 10

hash_table = [None] * SIZE

def hash_function(key):
    return key % SIZE


def insert(key, value):
    index = hash_function(key)

    hash_table[index] = value

    print(f"Inserted {value} at index {index}")


def delete(key):
    index = hash_function(key)

    if hash_table[index] is not None:
        print(f"Deleted {hash_table[index]} from index {index}")
        hash_table[index] = None
    else:
        print("Key not found")


def traverse():
    print("\nHash Table:")
    
    for i in range(SIZE):
        print(f"Index {i}: {hash_table[i]}")


while True:
    print("\n--- HASH TABLE OPERATIONS ---")
    print("1. Insert")
    print("2. Delete")
    print("3. Traverse")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        key = int(input("Enter key: "))
        value = input("Enter value: ")
        insert(key, value)

    elif choice == 2:
        key = int(input("Enter key to delete: "))
        delete(key)

    elif choice == 3:
        traverse()

    elif choice == 4:
        print("Program exited.")
        break

    else:
        print("Invalid choice!")
