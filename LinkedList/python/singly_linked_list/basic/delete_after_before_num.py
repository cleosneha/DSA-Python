class Node:
    def __init__(self, data, next = None):
        self.data = data
        self.next = next
class LinkedList:
    def insert_at_head(self,data,head):
        new_node = Node(data,head)
        return new_node
    
    def delete_after_num(self, data, head):
        if head is None:
            return None
        
        current_node = head
        while current_node:
            if current_node.data == data:
                if current_node.next:
                    current_node.next = current_node.next.next
                break
            current_node = current_node.next
            
    def delete_before_num(self, data, head):
        if head is None or head.next is None:
            return None
        
        prev_prev = None
        prev = head
        current_node = head.next
        
        while current_node:
            if current_node.data == data:
                # case1 : delete head
                if prev == head:
                    head = current_node
                    return head
                prev_prev.next = current_node
                return head
            prev_prev = prev
            prev=current_node
            current_node = current_node.next
        return head
            
    def print(self,head):
        current_node = head
        while current_node:
            print(current_node.data,"->",end=" ")
            current_node = current_node.next
        print("null")
        
l1 = LinkedList()
l1.head = None
l1.head = l1.insert_at_head(1,l1.head)
l1.head = l1.insert_at_head(2,l1.head)
l1.head = l1.insert_at_head(3,l1.head)
l1.head = l1.insert_at_head(4,l1.head)
l1.print(l1.head)
l1.delete_after_num(1,l1.head)
l1.print(l1.head)
l1.head = l1.delete_before_num(3,l1.head)
l1.print(l1.head)