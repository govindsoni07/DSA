class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class Stack:
    def __init__(self):
        self.top=None

    #push operation
    def push(self,data):
        new_node=Node(data)
        new_node.next=self.top
        self.top=new_node
        print(data, "pushed into stack")

    #pop operation
    def pop(self):
        if self.top is None:
            print("Stack ")
        else:
            print("Popped element:", self.top.data)
            self.top = self.top.next

    #peek operation
    def peek(self):
        if self.top is None:
            print("Stack is Empty")
        else:
            print("Peek element is  : ",self.top.data)

    #display
    def display(self):
        if self.top is None:
            print("Stack is empty")
        else:
            temp=self.top
            while temp is not None:
                print(temp.data)
                temp=temp.next

# Main program
s = Stack()

while True:
    print("\n1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. Display")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        value = int(input("Enter value: "))
        s.push(value)

    elif choice == 2:
        s.pop()

    elif choice == 3:
        s.peek()

    elif choice == 4:
        s.display()

    elif choice == 5:
        print("Program Exited")
        break

    else:
        print("Invalid Choice")