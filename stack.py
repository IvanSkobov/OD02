class Stack:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return self.items == [] # пустой список

    def push(self, item):
        self.items.append(item) # добавляем в конец

    def pop(self):
        return self.items.pop() # удаляем из конца

    def peek(self):
        return self.items[len(self.items)-1] # возвращаем последний

    def size(self):
        return len(self.items) # возвращаем длину




stack = Stack()
print(stack.is_empty())
stack.push(1)
stack.push(2)
stack.push(3)
print(stack.is_empty())
print(stack.peek())
print(stack.pop())
print(stack.size())