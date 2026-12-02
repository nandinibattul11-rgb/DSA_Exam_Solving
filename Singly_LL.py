#Linked List
class Node:
    def __init__(self,sid,sname,smarks):
        self.sid = sid
        self.sname = sname
        self.smarks = smarks
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.cnt = 0

    def add(self,new_node):
        if self.head is None:
            self.head = new_node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = new_node
        self.cnt+=1

    def search_id(self,key):
        temp = self.head
        while temp:
            if temp.sid == key:
                print("Student ID Found: ",temp.sid)
                return
            temp = temp.next
        print("Student ID",temp.pid,"Not Found")

    def update(self,key,marks):
        temp = self.head
        while temp:
            if temp.sid == key:
                temp.smarks = marks
                return
            temp = temp.next

    def display(self):
        temp = self.head
        while temp:
            print("Student ID:-",temp.sid)
            print("Student Name:-",temp.sname)
            print("Student Marks:-",temp.smarks)
            print("----------------------------")
            temp = temp.next

l1 = LinkedList()
l1.add(Node(101,"Aprajita",90))
l1.add(Node(102,"Shrutika",95))
l1.add(Node(103,"Nandini",94))
l1.add(Node(104,"Pallavi",91))
l1.display()
l1.search_id(103)
l1.update(101,92)
l1.display()
print("Total Students:",l1.cnt)