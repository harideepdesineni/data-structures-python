def enqueue(queue):
    value = input("Enter the value: ")
    queue.append(value)

def dequeue(queue):
    if queue:
        queue.pop(0)
    else:
        print("Queue is empty!")
    
def display_queue(queue):
    if queue:
        print("Front -> ", end = " ")
        for i in queue:
            print(i, end = " ")
        print("<- Rear")
    else:
        print("Queue is empty!")

def queue_menu():
    q = []
    while True:
        print("==== QUEUE MENU ====\n1. Enqueue\n2. Dequeue\n3. Display\n4. Search\n5. Size\n6. Back")
        choice = int(input("Select your choice: "))

        if choice == 1:
            enqueue(q)
            display_queue(q)
        elif choice == 2:
            dequeue(q)
            display_queue(q)
        elif choice == 3:
            display_queue(q)
        elif choice == 4:
            v = input("Enter the value: ")
            if v in q:
                print(f"Found at position {q.index(v) + 1}.")
            else:
                print("Value not found!")
        elif choice == 5:
            print(f"Size is {len(q)}.")
        elif choice == 6:
            print("Back to main menu")
            break
        else:
            print("Invalid choice!")

    
       