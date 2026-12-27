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