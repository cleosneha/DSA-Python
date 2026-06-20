class Node:
    def __init__(self, data, next = None, prev = None):
        self.data = data
        self.next = next
        self.prev = prev
        
class LinkedList:
    def insert_at_head(self, data, head):
        current = head
        new_node = Node(data, current)
        
        if head:
            head.prev = new_node
        head = new_node
        return head
    
    def delete_at_head(self, head):
        if head is None or head.next is None:
            return None
        current = head
        head = current.next
        current.next.prev = None
        return head
    
    def delete_at_end(self, head):
        current = head
        if current is None or current.next is None:
            return None
        while current.next:
            current = current.next
        current.prev.next = None
        return head
    
    def print(self, head):
        current = head
        while current:
            print(current.data, "<-> ", end="")
            current = current.next
        print("null")
        
l1 = LinkedList()
l1.head = None
l1.head = l1.insert_at_head(1, l1.head)
l1.head = l1.insert_at_head(2, l1.head)
l1.head = l1.insert_at_head(3, l1.head)
l1.head = l1.insert_at_head(4, l1.head)
l1.print(l1.head)
l1.head = l1.delete_at_head(l1.head)
l1.print(l1.head)
l1.head = l1.delete_at_end(l1.head)
l1.print(l1.head)
l1.head = l1.delete_at_end(l1.head)
l1.print(l1.head)
l1.head = l1.delete_at_end(l1.head)
l1.print(l1.head)
l1.head = l1.delete_at_end(l1.head)
l1.print(l1.head)
l1.head = l1.delete_at_head(l1.head)
l1.print(l1.head)

