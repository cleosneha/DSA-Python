class Node:
    def __init__(self, data, next = None):
        self.data = data
        self.next = next
        
class LinkedList:
    def insert_at_head(self, head, data):
        new_node = Node(data, head)
        return new_node
    def search(self, head, data):
        current_node = head
        while current_node:
            if current_node.data == data:
                return True
            current_node = current_node.next
        return False
    
l1 = LinkedList()
l1.head = None
l1.head = l1.insert_at_head(l1.head, 1)
l1.head = l1.insert_at_head(l1.head, 2)
l1.head = l1.insert_at_head(l1.head, 3)
l1.head = l1.insert_at_head(l1.head, 4)
l1.head = l1.insert_at_head(l1.head, 5)
num = 4
if l1.search(l1.head, num):
    print(f"{num} is present in the linked list ")
else:
    print(f"{num} is not present in the linked list ")
