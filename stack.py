def push(stack):
    value = input("Enter the value: ")
    stack.append(value)

def pop(stack):
    if stack:
        stack.pop()
    else:
        print("Stack is empty!")

def display_stack(stack):
    if stack:
        print("------")
        for i in reversed(stack):
            print("|", i ,"|")
            print("------")
    else:
        print("Stack is empty!")

def stack_menu():
    s = []
    while True:
        print("==== STACK MENU ====\n1. Push\n2. Pop\n3. Display\n4. Search\n5. Size\n6. Back")
        choice = int(input("Select your choice: "))
        if choice == 1:
            push(s)
            display_stack(s)
        elif choice == 2:
            pop(s)
            display_stack(s)
        elif choice == 3:
            display_stack(s)
        elif choice == 4:
            value = input("Enter the value: ")
            if value in s:
                print(f"Found at postion {s.index(value) + 1}.")
            else:
                print("Value not found!")
        elif choice == 5:
            print(f"Size is {len(s)}.")
        elif choice == 6:
            print("Back to main menu")
            break
        else:
            print("Invalid choice!")

    