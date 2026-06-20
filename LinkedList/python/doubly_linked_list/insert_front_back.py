class Node:
    def __init__(self, data, next = None, prev = None):
        self.data=data
        self.next=next
        self.prev=prev
        
class LinkedList:
    def insert_at_head(self, data, head):
        current_node = head
        new_node = Node(data, current_node)
        if head:
            head.prev = new_node
        head = new_node
        return head
    
    def insert_at_end(self, data, head):
        current_node = head
        new_node = Node(data)
        if head is None:
            head = new_node
            return head
        
        while current_node.next:
            current_node = current_node.next
        current_node.next = new_node
        new_node.prev = current_node
        return head
    
    def print(self, head):
        current_node = head
        while current_node:
            print(current_node.data, "<-> ", end="")
            current_node = current_node.next
        print("null")
    
l1 = LinkedList()
l1.head = None
l1.head = l1.insert_at_head(1,l1.head)
l1.head = l1.insert_at_head(2,l1.head)
l1.head = l1.insert_at_head(3,l1.head)
l1.head = l1.insert_at_head(4,l1.head)
l1.head = l1.insert_at_head(5,l1.head)
l1.print(l1.head)
l1.head = l1.insert_at_end(6,l1.head)
l1.print(l1.head)

l2 = LinkedList()
l2.head= None
l2.head = l2.insert_at_end(1, l2.head)
l2.print(l2.head)