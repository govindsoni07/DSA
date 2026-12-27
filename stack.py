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

    
        