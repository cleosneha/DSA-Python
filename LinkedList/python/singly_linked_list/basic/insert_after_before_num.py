class Node:
    def __init__(self, data, next = None):
        self.data = data
        self.next = next
        
class LinkedList:
    def insert_at_head(self,data,head):
        new_node = Node(data,head)
        return new_node
    def insert_after_num(self,data,num,head):
        current_node=head
        new_node = Node(num)
        found = 0
        while current_node:
            if current_node.data == data:
                found = 1
                new_node.next = current_node.next
                current_node.next = new_node
                break
            current_node = current_node.next
        if found == 0:
            print("Number not found") 
            
    def insert_before_num(self, data, num, head):
        current_node = head
        new_node = Node(num)
        prev = None
        found = 0
        
        # insert before head
        
        if head and head.data == data:
            new_node.next = head
            head = new_node
            return head
        
        while current_node:
            
            if current_node.data == data:
                found = 1
                new_node.next = current_node
                if prev:
                    prev.next = new_node
                break
            prev = current_node
            current_node = current_node.next
      
    def print(self,head):
        current_node = head
        while current_node:
            print(current_node.data,"->",end=" ")
            current_node = current_node.next
        print("null")
        
l1 = LinkedList()
l1.head = None

l1.head = l1.insert_at_head(1, l1.head)
l1.head = l1.insert_at_head(2, l1.head)
l1.head = l1.insert_at_head(3, l1.head)
l1.head = l1.insert_at_head(4, l1.head)
l1.print(l1.head)

l1.insert_after_num(1,5,l1.head)
l1.print(l1.head)

l1.insert_before_num(2,7,l1.head)
l1.print(l1.head)