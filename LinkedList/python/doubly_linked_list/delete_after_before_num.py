class Node:
    def __init__(self, data, next = None, prev = None):
        self.data=data
        self.next=next
        self.prev=prev

class LinkedList:
    def insert_at_head(self, data, head):
        current = head
        new_node = Node(data,current)
        if head:
            head.prev = new_node
        head = new_node
        return head
    
    def delete_after_num(self, data, head):
        found = 0
        current = head
        if head is None:
            return None
        if head.next is None:
            if head.data == data:
                return head
        
        while current:
            if current.data == data:
                found = 1
                after_delete_node = current.next.next
                # deletion of ending node
                if after_delete_node is None:
                    current.next = None
                    return head
                # normal case
                current.next = after_delete_node
                after_delete_node.prev = current
                return head
            current = current.next
                
        if found ==0:
            print("Number not found")
            return head
        
    def delete_before_num(self,data,head):
        current = head
        found = 0
        if head is None:
            return None
        if head.prev is None and head.data == data:
            found = 1
            return head
        
        while current:
            if current.data == data:
                found =1
                before_delete_node = current.prev.prev
                # delete head node
                if before_delete_node is None:
                    current.prev = None
                    head = current
                    return head
                #normal case
                before_delete_node.next = current
                current.prev = before_delete_node
                return head
            current = current.next
        
        if found == 0:
            print("Number not found")
            return head
            
    def print(self, head):
        current = head
        while current:
            print(current.data, "<-> ",end="")
            current = current.next
        print("null")
        
l1 = LinkedList()
l1.head = None
l1.head = l1.insert_at_head(1,l1.head)
l1.head = l1.insert_at_head(2,l1.head)
l1.head = l1.insert_at_head(3,l1.head)
l1.head = l1.insert_at_head(4,l1.head)
l1.print(l1.head)
l1.head = l1.delete_after_num(7,l1.head)
l1.print(l1.head)
l1.head = l1.delete_before_num(1,l1.head)
l1.print(l1.head)

l2 = LinkedList()
l2.head = None
l2.head = l2.insert_at_head(1,l2.head)
l2.head=l2.delete_after_num(8,l2.head)
l2.print(l2.head)