class Queue:
    def __init__(self): # конструктор
        self.items = []

    def is_empty(self): # пустая очередь
        return self.items == []

    def enqueue(self, item): # добавление в очередь
        self.items.insert(0, item)


    def size(self): # размер очереди
        return len(self.items)

    def peek(self): # возвращаем последний элемент
        return self.items[len(self.items)-1]

    def dequeue(self): # удаление из очереди
        return self.items.pop()

queue = Queue()
print(queue.is_empty())
queue.enqueue("действие 1")
queue.enqueue("действие 2")
queue.enqueue("действие 3")
queue.enqueue("действие 4")
print(queue.is_empty())
print(queue.size())
print(queue.peek())
print(queue.dequeue())
print(queue.size())