class StackQueue:
    def __init__(self):
        self.input = []
        self.output = []
    
    def push(self, x):
        self.input.append(x)
        
    def pop(self):
        if not self.output:
            while self.input:
                self.output.append(self.input.pop())
        
        if not self.output:
            print("Queue is empty")
            return
        
        return self.output.pop()
    
    def peek(self):
        if not self.output:
            while self.input:
                self.output.append(self.input.pop())
                
        if not self.output:
            print("Queue is empty")
            return
        
        return self.output[-1]
    
    def isEmpty(self):
        return not self.input and not self.output
    
    