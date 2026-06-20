class Node:
    def __init__(self, data, next=None, prev=None):
        self.data = data
        self.next = next
        self.prev = prev


def forward_traversal( head):
        current_node = head
        while current_node:
            print(current_node.data,"<-> ", end="")
            current_node = current_node.next
        print("null")
def backward_traversal(head):
        current = head
        while current.next:
            current = current.next
            
        while current:
            print(current.data,"<-> ", end="")
            current = current.prev
        print("null")
            

node1 = Node(1,prev=None)
node2 = Node(2,prev=node1)
node3 = Node(3,prev=node2)
node4 = Node(4,prev=node3)

node1.next = node2
node2.next = node3
node3.next = node4

forward_traversal(node1)
backward_traversal(node1)