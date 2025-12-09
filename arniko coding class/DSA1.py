import time
start_time= time.time()

for i in range(0,10):
    print(i)

print(time.time()- start_time)    



class Stack:
    def __init__(self):
        self.stack = []

    def push(self, element):
        self.stack.append(element)

    def is_empty(self):
        return len(self.stack)==0
    
    def pop(self):
        return self.stack.pop()
    
    def peek(self):
        return self.stack[-1]

    def size(self):
        return len(self.stack)




mystack=Stack()
mystack.push(12)
mystack.push(45)
mystack.push(45)
mystack.push(65)
mystack.push(34)
mystack.push(76)

print(f"original stack: {mystack.stack}")
print(f"popped element: {mystack.pop()}")
print(f"stack after popped: {mystack.stack}")
print(f"accessed element: {mystack.peek()}")
print(f"size of stack: {mystack.size()}")












