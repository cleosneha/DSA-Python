class Node:
    def __init__(self, data, next=None, prev=None):
        self.data = data
        self.next = next
        self.prev = prev
        
class LinkedList:
    def print(self,head):
        while head:
            print(head.data,"<-> ", end="")
            head = head.next
        print("null")
        
    def reverse(self, head):
        curr = head
        while curr:
            last = curr.prev
            curr.prev = curr.next
            curr.next = last
            # since we have swapped to next and prev, we will move ahead in the list by accessing prev
            curr = curr.prev
            
        if last is not None:
            head = last.prev
            
        return head
        
        
def convert_from_arr(arr):
    head = Node(arr[0])
    prev = head
    for i in range(1,len(arr)):
        new_node = Node(arr[i])
        new_node.prev = prev
        prev.next = new_node
        prev = new_node
    return head

arr = [10,20,30,40,50,60]
head = convert_from_arr(arr)
l1 = LinkedList()
l1.head = head
l1.print(head)
l1.head = l1.reverse(head)
l1.print(l1.head)