# Create Node
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Linked List
class LinkedList:
    def __init__(self):
        self.head = None

    # Insert at beginning
    def insert_begin(self, x):
        new = Node(x)
        new.next = self.head
        self.head = new

    # Insert at end
    def insert_end(self, x):
        new = Node(x)

        if self.head == None:
            self.head = new
        else:
            temp = self.head

            while temp.next != None:
                temp = temp.next

            temp.next = new

    # Display
    def display(self):
        temp = self.head

        while temp != None:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("None")

    # Count nodes
    def count(self):
        temp = self.head
        c = 0

        while temp != None:
            c = c + 1
            temp = temp.next

        print("Count:", c)

    # Search element
    def search(self, x):
        temp = self.head

        while temp != None:
            if temp.data == x:
                print("Element found")
                return

            temp = temp.next

        print("Element not found")

    # Delete element
    def delete(self, x):
        if self.head == None:
            print("List is empty")

        elif self.head.data == x:
            self.head = self.head.next

        else:
            temp = self.head

            while temp.next != None:
                if temp.next.data == x:
                    temp.next = temp.next.next
                    return

                temp = temp.next

            print("Element not found")

    # Reverse linked list
    def reverse(self):
        prev = None
        temp = self.head

        while temp != None:
            next_node = temp.next
            temp.next = prev
            prev = temp
            temp = next_node

        self.head = prev


# Main program
l = LinkedList()

l.insert_end(10)
l.insert_end(20)
l.insert_end(30)

l.display()

l.count()

l.search(20)

l.delete(20)
l.display()

l.reverse()
l.display()