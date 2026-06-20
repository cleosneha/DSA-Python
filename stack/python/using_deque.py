from collections import deque

stack = deque()
stack.append(2)
stack.append(3)
stack.append(4)
stack.append(5)
print(stack.pop())
print(stack[-1])