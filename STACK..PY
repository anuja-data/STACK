# Node
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Stack
class Stack:
    def __init__(self):
        self.top = None
        self.max_size = 5

    # Insert element
    def push(self, x):
        if self.is_full():
            print("Stack is full")
        else:
            new = Node(x)
            new.next = self.top
            self.top = new

    # Remove element
    def pop(self):
        if self.is_empty():
            print("Stack is empty")
        else:
            print("Removed:", self.top.data)
            self.top = self.top.next

    # Show top element
    def peek(self):
        if self.is_empty():
            print("Stack is empty")
        else:
            print("Top:", self.top.data)

    # Check empty
    def is_empty(self):
        return self.top == None

    # Count elements
    def size(self):
        count = 0
        temp = self.top

        while temp != None:
            count = count + 1
            temp = temp.next

        return count

    # Check full
    def is_full(self):
        return self.size() == self.max_size

    # Display stack
    def display(self):
        temp = self.top

        while temp != None:
            print(temp.data)
            temp = temp.next

    # Reverse stack
    def reverse(self):
        prev = None
        current = self.top

        while current != None:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        self.top = prev


# Main program
s = Stack()

s.push(10)
s.push(20)
s.push(40)

s.display()

s.peek()

s.pop()

print("Size:", s.size())

s.reverse()

print("Reverse stack:")
s.display()