class Node:
    def __init__(self,data):
        self.left = None
        self.data = data
        self.right = None

class BST:
    def __init__(self):
        self.root = None
#Q1 Insert Examination Scores 
    def insert(self,new_node):
        if self.root is None:
            self.root = new_node
            return
        temp = self.root
        while True:
            if new_node.data < temp.data:
                if temp.left is None:
                    temp.left = new_node
                    return
                temp = temp.left
            else:
                if temp.right is None:
                    temp.right = new_node
                    return
                temp = temp.right
#Q2 Displaying Scores in Ascending Order
    def inorder(self,temp):
        if temp:
            self.inorder(temp.left)
            print(temp.data,end=" ")
            self.inorder(temp.right)
#Q5 Searching for a Particular Score
    def search(self,key):
        temp = self.root
        while temp:
            if temp.data == key:
                print("Score",temp.data,"Found")
                return
            elif key < temp.data:
                temp = temp.left
            else:
                temp = temp.right
        print("Score",key,"not Found")
    def count(self, temp):
        if temp is None:
            return 0
        if temp.data > 50:
            return 1 + self.count(temp.left) + self.count(temp.right)
        return self.count(temp.left) + self.count(temp.right)
#Q3 Finding the Highest and Lowest Score
    def find_minmax(self,temp):
        temp = self.root
        while temp.left:
            temp = temp.left
        print("\nMin Value: ",temp.data)
        temp = self.root
        while temp.right:
            temp = temp.right
        print("Max Value: ",temp.data)
#Q7 Finding Average of all Scores
    def total(self, temp):
        if temp is None:
            return 0
        return temp.data + self.total(temp.left) + self.total(temp.right)

    def count(self, temp):
        if temp is None:
            return 0
        return 1 + self.count(temp.left) + self.count(temp.right)
bt = BST()
bt.insert(Node(45))
bt.insert(Node(78))
bt.insert(Node(32))
bt.insert(Node(89))
bt.insert(Node(56))
bt.insert(Node(92))
bt.insert(Node(67))
bt.insert(Node(34))
bt.insert(Node(85))
bt.insert(Node(73))
bt.insert(Node(61))
bt.insert(Node(98))
print("Inorder Traversal..")
bt.inorder(bt.root)
bt.find_minmax(bt.root)
bt.search(61)
avg = bt.total(bt.root) / bt.count(bt.root)
print("Average Score:", avg)
print("Scores Above 50 are:",bt.count(bt.root))
