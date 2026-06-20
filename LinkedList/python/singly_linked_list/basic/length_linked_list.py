class Node:
    def __init__(self, data, next = None):
        self.data = data
        self.next = next
    
class LinkedList:
    def insert_at_head(self, head, data):
        new_node = Node(data, head)
        head = new_node
        return head
    def length(self, head):
        current_node = head
        count = 0
        while current_node != None:
            count += 1
            current_node = current_node.next
        return count

l1 = LinkedList()
l1.head = None
l1.head = l1.insert_at_head(l1.head, 1)
l1.head = l1.insert_at_head(l1.head, 2)
l1.head = l1.insert_at_head(l1.head, 3)
l1.head = l1.insert_at_head(l1.head, 4)
l1.head = l1.insert_at_head(l1.head, 5)
length = l1.length(l1.head)
print("The length of linked list is: ", length)