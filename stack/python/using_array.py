class ArrayStack:
    def __init__(self,size=10000):
        self.stackArray = [0] * size
        self.capacity = size
        self.topIndex = -1
        
    def push(self, num):
        if self.topIndex >= self.capacity - 1:
            print("Stack overflow")
            return
        self.topIndex += 1
        self.stackArray[self.topIndex] = num
        
    def pop(self):
        if self.topIndex == -1:
            print("Stack Underflow")
            return
        pop_ele = self.stackArray[self.topIndex]
        self.topIndex -= 1
        return pop_ele 
    
    def isEmpty(self):
        return self.topIndex == -1
    
    def top(self):
        if self.topIndex == -1:
            print("Stack underflow")
            return 
        return self.stackArray[self.topIndex]
    
stack = ArrayStack()
stack.top()
print(stack.isEmpty())
stack.push(1)
stack.push(2)
stack.push(3)
print(stack.top())
print(stack.isEmpty())
print(stack.pop())
print(stack.top())