class Node:
    def __init__(self, data, next = None):
        self.data=data
        self.next=next

class LinkedList:
    def insert_at_head(self, data, head):
        nn=Node(data,head)
        return nn
    def insert_at_end(self, data,head):
        nn = Node(data)
        current_node=head
        while current_node.next != None:
            current_node = current_node.next
        current_node.next = nn
    def print(self, head):
        current_node = head
        while current_node:
            print(current_node.data,"-> ",end="")
            current_node = current_node.next
        print("null")

l1 = LinkedList()
l1.head = None

l1.head = l1.insert_at_head(1, l1.head)
l1.head = l1.insert_at_head(2, l1.head)
l1.head = l1.insert_at_head(3, l1.head)
l1.head = l1.insert_at_head(4, l1.head)
l1.print(l1.head)
l1.insert_at_end(5,l1.head)
l1.print(l1.head)