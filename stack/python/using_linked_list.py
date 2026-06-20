class Node:
    def __init__(self, data, next = None):
        self.data = data
        self.next = None
        
class LinkedListStack:
    def __init__(self):
        self.top = None
        self.size = 0
    
    def push(self,data):
        new_node = Node(data)
        
        new_node.next = self.top
        self.top = new_node
        
        self.size += 1
        
    def pop(self):
        if self.top is None :
            print("stack underflow")
            return 
        popped_element = self.top
        self.top = self.top.next
        self.size -= 1
        return popped_element.data
    
    def peek(self):
        if self.top is None:
            print("Stack underflow")
            return 
        print(self.top.data)
        
    def isEmpty(self):
        return self.top == None
    
stack = LinkedListStack()
stack.peek()
stack.push(1)
stack.push(2)
stack.push(3)
stack.peek()
print(stack.pop())
stack.peek()
print(stack.isEmpty())