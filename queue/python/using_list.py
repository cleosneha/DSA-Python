class Queue:
    def __init__(self):
        self.queue = []
        
    def enqueue(self,data):
        self.queue.append(data)
        print(f"Pushed element: {data}")
        
    def dequeue(self):
        if self.is_empty():
            print("Queue underflow")
            return
        return self.queue.pop(0)
    
    def peek(self):
        if self.is_empty():
            print("Queue underflow")
            return
        return self.queue[0]
    
    def is_empty(self):
        return len(self.queue) == 0
    
    def get_size(self):
        return len(self.queue)
    
q = Queue()
q.enqueue(2)
q.enqueue(3)
q.enqueue(4)
q.enqueue(5)

print(q.dequeue())

print(q.peek())