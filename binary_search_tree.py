class Node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None

class BinarySearchTree:
    def __init__(self):
        self.root=None

    # insertion node
    def insert(self,root,data):
        if root is None:
            return Node(data)
        if data<root.data:
            root.left=self.insert(root.left,data)
        elif data>root.data:
            root.right=self.insert(root.right,data)
        return root

    #searching
    def search(self,root,key):
        if root is None:
            return False
        if root.data==key:
            return True
        elif key<root.data:
            return self.search(root.left,key)
        else:
            return self.search(root.right,key)

    #inorder
    def inorder(self,root):
        if root:
            self.inorder(root.left)
            print(root.data,end=" ")
            self.inorder(root.right)

    #preorder
    def preorder(self,root):
        if root:
            print(root.data,end=" ")
            self.preorder(root.left)
            self.preorder(root.right)

    #postorder
    def postorder(self,root):
        if root:
            self.postorder(root.left)
            self.postorder(root.right)
            print(root.data,end=" ")

    #min value
    def find_min(self,root):
        while root.left:
            root=root.left
        return root.data

    #max value
    def find_max(self,root):
        while root.right:
            root=root.right
        return root.data

#main()

bst=BinarySearchTree()
bst.root=bst.insert(bst.root,10)
bst.root=bst.insert(bst.root,20)
bst.root=bst.insert(bst.root,30)
bst.root=bst.insert(bst.root,40)
bst.root=bst.insert(bst.root,10)
bst.root=bst.insert(bst.root,50)

print("\nIn Order:")
bst.inorder(bst.root)

print("\nPre Order :")
bst.preorder(bst.root)

print("\nPost Order :")
bst.postorder(bst.root)

print("\nSerach : ",bst.search(bst.root,30))

print("\nMin Value : ",bst.find_min(bst.root))

print("\nMax Value : ",bst.find_max(bst.root))