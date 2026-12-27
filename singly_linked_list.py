class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class SingleLinkedList:
    def __init__(self):
        self.head=None

    def append(self,data):
        new_node=Node(data)
        if self.head is None:
            self.head=new_node
        else:
            temp=self.head
            while temp.next is not None:
                temp=temp.next
            temp.next=new_node

    def traversal(self):
        if self.head is None:
            print("SLL is Empty")
        else:
            temp=self.head
            while temp is not None:
                print(temp.data,end="->")
                temp=temp.next

    def insert(self,pos,data):
        new_node=Node(data)
        if pos==0:
            new_node.next=self.head
            self.head=new_node
        else:
            temp=self.head
            prev_node=None
            count=0
            while temp is not None and count<pos:
                prev_node=temp
                temp=temp.next
                count+=1
            prev_node.next=new_node
            new_node.next=temp

    def delete(self,data):
        if self.head is None:
            print("Linked List is empty!")
            return
        if data==self.head.data:
            self.head=self.head.next
            return
        temp=self.head
        while temp.next is not None:
            if temp.next.data==data:
                temp.next=temp.next.next
                return
            temp=temp.next
        print("Element not found")

sll = SingleLinkedList()

sll.append(10)
sll.append(20)
sll.append(30)
sll.append(40)

sll.traversal()
print()

sll.insert(2, 25)
sll.traversal()
print()

sll.delete(25)
sll.traversal()