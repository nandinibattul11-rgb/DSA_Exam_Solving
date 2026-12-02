class Railway:
    def __init__(self,ticket_id):
        self.ticket_id = ticket_id
        self.next = None

class stack:
    def __init__(self):
        self.top = None
        self.cnt = 0

    def isempty(self):
        if self.top is None:
            print("Stack is Empty..")

    def push(self,new_node):
        new_node.next = self.top
        self.top = new_node
        self.cnt += 1
    #Q3 Cancelled the most recently booked Ticket
    def pop(self):
        if self.top is None:
            print("Stack is Empty..")
        else:
            temp = self.top
            print("Popped Element is: ",temp.ticket_id)
            self.top = self.top.next
            temp = None
            self.cnt -= 1
    #Q5 Searching for a Particular ID
    def search_ticket(self,key):
        temp = self.top
        while temp:
            if temp.ticket_id == key:
                print("Ticket ID Found: ",temp.ticket_id)
                return
            temp = temp.next
        print("Ticket ID Not Found")
            
    def print(self):
        if self.top is None:
            print("Stack is Empty..")
        else:
            print("Stack Contents Are...")
            temp = self.top
            while temp:
                print(temp.ticket_id)
                temp = temp.next

st = stack()
st.push(Railway(1))
st.push(Railway(2))
st.push(Railway(3))
st.push(Railway(4))
st.print()
#Q4 Display the cancelled ticket ID
st.pop()
st.search_ticket(6)
#Q6 Displayed Total Number of Booked tickets
print("Total Booking ID's:-",st.cnt)