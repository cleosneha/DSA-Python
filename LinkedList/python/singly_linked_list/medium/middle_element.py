# Tortoise and Hare pattern
# slow and fast patterns
class Node: 
    def __init__(self, data, next=None):
        self.data = data
        self.next = next
        
class LinkedList:
    def middle_element(self,head):
        slow = head
        fast = head
        while fast and fast.next and slow:
            fast = fast.next.next
            slow = slow.next
        return slow
    
    def print(self, head):
        current = head
        while current:
            print(current.data,"<-> ", end="")
            current = current.next
        print("null")
        
def conversion(arr):
    head = Node(arr[0])
    prev = head
    for i in range(1,len(arr)):
        new_node = Node(arr[i])
        prev.next = new_node
        prev = new_node
    return head

arr = [10,20,30,40,50,60,70,80]

l1 = LinkedList()

l1.head = conversion(arr)

l1.print(l1.head)

mid_element = l1.middle_element(l1.head)

print(mid_element.data)

    
