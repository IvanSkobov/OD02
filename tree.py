class Node():

    def __init__(self, key):# конструктор
        self.left = None # левое поддерево
        self.right = None # правое поддерево
        self.val = key #  ключ

    # Функция для добавления нового узла
def insert(root, key): # добавление узла
        if root is None: # если дерево пустое
            return Node(key) # создаем новый узел
        if root.val == key: # если узел существует
            return root # возвращаем узел
        if root.val < key: # если ключ больше узла
            root.right = insert(root.right, key) # добавляем в правое поддерево
        else:
            root.left = insert(root.left, key) # добавляем в левое поддерево
        return root

    # Функция для обхода дерева в порядке "сначала левое поддерево, потом правое"

root = Node(70)
root = insert(root, 50)
root = insert(root, 90)
root = insert(root, 30)
root = insert(root, 60)
root = insert(root, 80)
root = insert(root, 100)
root = insert(root, 10)
root = insert(root, 40)
