from stack import stack_menu
from queue import queue_menu
from linked_list import linked_list_menu

while True:
    print("=" * 25)
    print("DATA STRUCTURE VISUALIZER")
    print("=" * 25)
    print("1. Stack\n2. Queue\n3. Linked List\n4. Exit")
    choice = int(input("Select your choice: "))

    if choice == 1:
        stack_menu()
    elif choice == 2:
        queue_menu()
    elif choice == 3:
        linked_list_menu()
    elif choice == 4:
        print("Bye!")
        break
    else:
        print("Invalid choice!")
