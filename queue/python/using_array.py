class ArrayQueue:
    def __init__(self):
        # array to store queue elements
        self.arr = [0]*10
        # start and end of queue
        self.start = -1
        self.end = -1
        # curr size and max size
        self.currSize = 0
        self.maxSize = 10
    
    def push(self, data):
        if self.currSize == self.maxSize:
            print("Queue full")
            return
        
        if self.start == -1:
            self.start = 0
            self.end = 0
        else:
            self.end = (self.end+1)%self.maxSize
        self.arr[self.end] = data
        self.currSize += 1
        
    def pop(self):
        if self.start == -1:
            print("Not enough elements")
            return
        popped = self.arr[self.start]
        
        if self.currSize == 1:
            self.start = -1
            self.end = -1
        else:
            self.start = (self.start + 1) % self.maxSize
        
        self.currSize -=1
        return popped
    
    def peek(self):
        if self.start == -1:
            print("Queue is empty")
            return
        return self.arr[self.start]
    
    def isEmpty(self):
        return self.currSize == 0
    
queue = ArrayQueue()
queue.peek()
queue.pop()
queue.push(1)
queue.push(2)
queue.push(3)
queue.push(4)
print(queue.peek())
queue.pop()
print(queue.peek())