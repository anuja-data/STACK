# Stack = LIFO (Last In First Out)
# Push and pop happen at the TOP only.
# In a linked list stack, the TOP is the first node of the list.

class Node:
    def __init__(self, data):
        self.data = data          # store node value
        self.next = None          # link to the node below


class Stack:
    def __init__(self, size):
        self.top = None           # initially stack is empty
        self.count = 0            # number of elements in the stack
        self.size = size          # maximum size

    # isEmpty
    def is_empty(self):
        return self.top is None

    # isFull
    def is_full(self):
        return self.count == self.size

    # Push operation (put on top)
    def push(self, data):
        if self.is_full():
            print("Stack is full")
            return
        new_node = Node(data)         # make a new node
        new_node.next = self.top      # new node points to the old top
        self.top = new_node           # new node becomes the top
        self.count = self.count + 1

    # Pop operation (remove from top)
    def pop(self):
        if self.is_empty():
            print("Stack is empty")
            return None
        data = self.top.data          # save the top value
        self.top = self.top.next      # top moves one node down
        self.count = self.count - 1
        return data

    # Peek / Top operation (see the top, do not remove)
    def peek(self):
        if self.is_empty():
            print("Stack is empty")
            return None
        return self.top.data

    # Display stack
    def display(self):
        if self.is_empty():
            print("Stack is empty")
            return
        temp = self.top
        print("Top")
        while temp is not None:
            print(temp.data)
            temp = temp.next
        print("Bottom")

    # Reverse a stack (pop from this stack, push into a helper stack)
    def reverse(self):
        helper = Stack(self.size)     # helper (temporary) stack
        while not self.is_empty():
            helper.push(self.pop())   # order flips while moving
        self.top = helper.top         # helper now has the reversed elements
        self.count = helper.count


s = Stack(4)                          # creates Stack obj with size 4

print("isEmpty:", s.is_empty())
values = [10, 20, 30, 40, 50]
# push all elements one by one
for value in values:
    s.push(value)                     # the 5th push shows "Stack is full"

s.display()
print("isFull:", s.is_full())
print("Top element:", s.peek())
print("Popped:", s.pop())
s.display()

s.reverse()
print("After reverse")
s.display()
