class Stack:
    def __init__(self):
        self.stack = []
        
    def push(self, item):
        self.stack.append(item)
        
    def pop(self):
        if self.is_empty():
            print("Stack Underflow")
            return
        return self.stack.pop()
    
    def peek(self):
        if self.is_empty():
            print("Stack Underflow")
            return
        return self.stack[-1]
    
    def is_empty(self):
        return len(self.stack) == 0
    
    def size(self):
        return len(self.stack)
    
s1 = Stack()
s1.push(4)
s1.push(4)
s1.push(4)
s1.push(4)

print(s1.pop())
print(s1.pop())
print(s1.pop())
print(s1.pop())
print(s1.pop())