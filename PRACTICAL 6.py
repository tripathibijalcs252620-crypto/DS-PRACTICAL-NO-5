class PriorityQueue:
    def __init__(self, max_capacity):
        self.queue = []
        self.max_capacity = max_capacity

    def is_empty(self):
        return len(self.queue) == 0

    def is_full(self):
        return len(self.queue) == self.max_capacity

    def enqueue(self, item, priority):
        if self.is_full():
            print("Priority Queue is full. Cannot enqueue.")
            return

        self.queue.append((item, priority))
        self.queue.sort(key=lambda x: x[1])  
        print(f"Enqueued: {item} with priority {priority}")

    def dequeue(self):
        if self.is_empty():
            print("Priority Queue is empty. Cannot dequeue.")
            return

        item, priority = self.queue.pop(0)
        print(f"Dequeued: {item}")

    def traverse(self):
        if self.is_empty():
            print("Priority Queue is empty.")
        else:
            print("Priority Queue contains:")
            for item, priority in self.queue:
                print(f"Item: {item}, Priority: {priority}")

    def show_ascending(self):
        if self.is_empty():
            print("Priority Queue is empty.")
        else:
            print("Priority Queue in Ascending Order:")
            for item, priority in sorted(self.queue, key=lambda x: x[1]):
                print(f"Item: {item}, Priority: {priority}")

    def show_descending(self):
        if self.is_empty():
            print("Priority Queue is empty.")
        else:
            print("Priority Queue in Descending Order:")
            for item, priority in sorted(self.queue, key=lambda x: x[1], reverse=True):
                print(f"Item: {item}, Priority: {priority}")


def main():
    while True:
        try:
            max_capacity = int(input("Enter the maximum capacity of the Priority Queue: "))
            if max_capacity > 0:
                break
            else:
                print("Capacity must be greater than 0.")
        except ValueError:
            print("Invalid input. Please enter an integer.")

    pq = PriorityQueue(max_capacity)

    while True:
        print("\nPriority Queue Menu:")
        print("1. Enqueue")
        print("2. Dequeue")
        print("3. Traverse")
        print("4. Check if Empty")
        print("5. Check if Full")
        print("6. Show Ascending Order")
        print("7. Show Descending Order")
        print("8. Exit")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid choice.")
            continue

        if choice == 1:
            item = input("Enter item to enqueue: ")
            try:
                priority = int(input("Enter priority: "))
                pq.enqueue(item, priority)
            except ValueError:
                print("Priority must be an integer.")

        elif choice == 2:
            pq.dequeue()

        elif choice == 3:
            pq.traverse()

        elif choice == 4:
            if pq.is_empty():
                print("Priority Queue is empty.")
            else:
                print("Priority Queue is not empty.")

        elif choice == 5:
            if pq.is_full():
                print("Priority Queue is full.")
            else:
                print("Priority Queue is not full.")

        elif choice == 6:
            pq.show_ascending()

        elif choice == 7:
            pq.show_descending()

        elif choice == 8:
            print("Exiting...")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
