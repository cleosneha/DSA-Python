class Node:
    def __init__(self, data, next= None, prev = None):
        self.data = data
        self.next=next
        self.prev = prev
        
def conversion(arr):
    head = Node(arr[0])
    prev = head
    for i in range(1,len(arr)):
        new_node = Node(arr[i])
        new_node.prev = prev
        prev.next = new_node
        prev = new_node
    return head

def print_list(head):
    current = head
    while current:
        print(current.data, "<-> ",end="")
        current = current.next
    print("null")
arr = [10,20,30,40,50,60]
head = conversion(arr)
print_list(head)
