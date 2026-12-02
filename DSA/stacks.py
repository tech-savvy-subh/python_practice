#Stack is a data structure in python which is built on LIFO structure.
#Last in First Out.
#It has few methods
# Push: Adds a new element on the stack.
# Pop: Removes and returns the top element from the stack.
# Peek: Returns the top (last) element on the stack.
# isEmpty: Checks if the stack is empty.
# Size: Finds the number of elements in the stack.
##Let's implement a stack
class Stack:
    def __init__(self):
        self.stack=[]
    def push(self,element):
        self.stack.append(element)
    def isEmpty(self):
        return len(self.stack) == 0
    def pop(self):
        if self.isEmpty():
            return "Stack is Empty"
        return self.stack.pop()
    def peek(self):
        if self.isEmpty():
            return "Stack is Empty"
        return self.stack[-1]
    def size(self):
        return len(self.stack)
s1=Stack()
s1.push(10)
print(s1.stack)
print(s1.peek())
print(s1.size())
