class Node:
    def __init__(self,data,next=None):
        self.data = data
        self.next = next
        
def traverseAndPrint(head):
    currentNode = head
    while currentNode != None:
        print(currentNode.data,"->",end="")
        currentNode = currentNode.next
        
    print("null")
        
node1 = Node(1)
node2 = Node(2)
node3 = Node(3)
node4 = Node(4)
node5 = Node(5)

node1.next = node2
node2.next = node3
node3.next = node4
node4.next = node5

traverseAndPrint(node1)
    