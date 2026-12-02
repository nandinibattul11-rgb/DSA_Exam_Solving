#Queue
class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class Queue:
    def __init__(self):
        self.front = None
        self.rear = None
        self.cnt = 0

    def enqueue(self,new_node):
        if self.rear is None:
            self.front = new_node
            self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node
        self.cnt += 1

    def dequeue(self):
        if self.front is None:
            print("Queue is Empty")
        else:
            temp = self.front
            print("Deleted Element:- ",temp.data)
            self.front = self.front.next
            if self.front is None:
                self.rear = None
            temp = None
            self.cnt -= 1
          
            
    def search_key(self,key):
        temp = self.front
        while temp:
            if temp.data == key:
                print("Element",key,"is Found")
                return
            temp = temp.next
        print("Element",key,"is Not Found")

    def min_max(self):
        temp = self.front
        if temp is None:
            print("Queue is Empty")
            return
        min=max= temp.data
        while temp:
            if temp.data < min:
                min = temp.data
            if temp.data > max:
                max = temp.data
            temp = temp.next
        print("Min Value:",min)
        print("Max Value:",max)

    def display(self):
        if self.front is None:
            print("Queue is Empty..")
        else:
            print("Queue Elements Are ")
            temp = self.front
            while temp:
                print(temp.data)
                temp = temp.next

qe = Queue()
qe.enqueue(Node(12))
qe.enqueue(Node(13))
qe.enqueue(Node(1))
qe.enqueue(Node(18))
qe.enqueue(Node(22))
qe.enqueue(Node(11))
qe.display()
# qe.dequeue()
# print("After Deleletion")
# qe.display()
qe.search_key(14)
qe.min_max()
print("Total Elements Are:- ",qe.cnt)