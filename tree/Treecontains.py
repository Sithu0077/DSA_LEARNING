class Node:
    def __init__(self,value):
        self.value = value
        self.left = None
        self.right = None

class BinarySearchTree:
    def __init__(self):
        self.root = None
    
    def insert(self,value):
        new_node = Node(value)
        if self.root is None:
            self.root = new_node
            return True
        temp = self.root
        while(True):
            if new_node.value == temp.value:
                return False
            if new_node.value < temp.value:
                if temp.left is None:
                    temp.left = new_node
                    return True
                temp = temp.left
            else:
                if temp.right is None:
                    temp.right = new_node
                    return True
                temp = temp.right

    def contains(self,value):
        temp = self.root
        while temp is not None:
            if value < temp.value:
                temp = temp.left
            elif value > temp.value:
                temp = temp.right
            else:
                return True
        return False


my_Tree = BinarySearchTree()

print(my_Tree.insert(47))
print(my_Tree.insert(21))
print(my_Tree.insert(76))
print(my_Tree.insert(18))
print(my_Tree.insert(27))
print(my_Tree.insert(52))
print(my_Tree.insert(82),'\n')


print(my_Tree.contains(27))

print(my_Tree.contains(17))