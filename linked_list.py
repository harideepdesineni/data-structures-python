class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def insert(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next

        current.next = new_node

    def delete(self, value):
        if self.head is None:
            print("List is empty.")
            return
        if self.head.data == value:
            self.head = self.head.next
            return
        current = self.head
        while current.next and current.next.data != value:
            current = current.next
        if current.next is None:
            print("Value not found.")
        else:
            current.next = current.next.next

    def display(self):
        if self.head is None:
            print("List is empty.")
            return
        current = self.head
        while current:
            print(current.data, "->", end = " ")
            current = current.next
        print(None)

    def search(self, value):
        if self.head is None:
            print("List is empty!")
            return
        pos = 0
        current = self.head
        while current and current.data != value:
            current = current.next
            pos += 1
        if current is None:
            print("Value not found!")
        else:
            pos += 1
            print(f"Found at position {pos}.")

    def length(self):
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next
        print(f"Length is {count}."  )




def linked_list_menu():
    ll = LinkedList()
    while True:
        print("==== LINKED LIST MENU ====\n1. Insert (at end)\n2. Delete\n3. Display\n4. Search\n5. Length\n6. Back")
        choice = int(input("Select your choice: "))

        if choice == 1:
            v = int(input("Enter the value: "))
            ll.insert(v)
            ll.display()
        elif choice == 2:
            v = int(input("Enter the value: "))
            ll.delete(v)
            ll.display()
        elif choice == 3:
            ll.display()
        elif choice == 4:
            v = int(input("Enter the value: "))
            ll.search(v)
        elif choice == 5:
            ll.length()
        elif choice == 6:
            print("Back to main menu")
            break
        else:
            print("Invalid choice!")
