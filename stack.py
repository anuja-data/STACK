class Node:
    def __init__(self,Value):
        self.data=Value
        self.next=None

class stack:
    def __init__(self):
        self.top=None
    def isempty(self):
        return self.top is None
    def push(self,new_node):
        new_node.next=self.top
        self.top=new_node

    def pop(self):
        if self.isempty():
            print("stack is empty")
        else:
            temp=self.top
            print("poped Element:",temp.data)
            self.top=self.top.next
            temp=None

    def print(self):
        if self.isempty():
            print("stack is empty")
        else:
            print("stack contains...")
            temp=self.top
            while temp:
                print(temp.data)
                temp=temp.next
    # reverse stack using another stack
    def reverse(self):
        temp=self.top
        while temp:
            s1.push(Node(temp.data))
            temp=temp.next

s=stack()
s1=stack()
s.push(Node(10))
s.push(Node(20))
s.push(Node(30))
s.push(Node(40))
s.push(Node(50))
s.print()
# s.pop()
# s.pop()
# s.pop()
# s.pop()
# s.pop()
# s.pop()
# s.print()
s.reverse()
s1.print()