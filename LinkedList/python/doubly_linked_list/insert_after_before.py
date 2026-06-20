class Node:
    def __init__(self, data, next = None, prev = None):
        self.data = data
        self.next = next
        self.prev = prev
        
class LinkedList:
    def insert_at_head(self, data, head):
        new_node = Node(data)
        new_node.next = head

        if head:
            head.prev = new_node

        return new_node
    
    def insert_after_num(self, num, data, head):
        new = Node(num)
        current_node = head
        if head is None:
            head = current_node
            return head
        while current_node:
            if current_node.data == data:
                # last node
                if current_node.next == None:
                    current_node.next = new
                    new.prev = current_node
                    return head
                # normal case
                else:
                    new.next = current_node.next
                    new.prev = current_node
                    current_node.next.prev = new
                    current_node.next = new
                    return head
            current_node = current_node.next
        return head
    
    def insert_before_num(self, num, data, head):
        new = Node(num)
        current = head
        
        while current:
            if current.data == data:
                # insert at head
                if current.prev == None:
                    new.next = current
                    current.prev = new
                    head = new
                    return head
                
                new.next = current
                new.prev = current.prev
                current.prev.next = new
                current.prev = new
                return head
            current = current.next
        return head
    
    def print(self, head):
        current = head
        while current:
            print(current.data, "<-> ", end="")
            current = current.next
        print("null")
    
    
l1 = LinkedList()
l1.head = None
l1.head = l1.insert_at_head(1,l1.head)
l1.head = l1.insert_at_head(2,l1.head)
l1.head = l1.insert_at_head(3,l1.head)
l1.head = l1.insert_at_head(4,l1.head)
l1.head = l1.insert_at_head(5,l1.head)
l1.print(l1.head)
l1.head = l1.insert_after_num(6,5,l1.head)
l1.print(l1.head)
l1.head = l1.insert_before_num(7,1,l1.head)
l1.print(l1.head)