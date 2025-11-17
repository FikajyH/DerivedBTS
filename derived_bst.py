
# Derived BST Class
# Fikajy Hariveloniaina
#Date: 2025-11-16


from bst import BST, Node  
from collections import deque

class Derived_BST(BST): 

    def __init__(self):
        super().__init__()

    def is_leaf(self, key):#Return True if the node is a leaf 
        node = self.search(key)
        if node is None:
            return False
        return node.left is None and node.right is None

    def is_branch(self, key):#Return True if the node is a branch 
        node = self.search(key)
        if node is None:
            return False
        return node.left is not None or node.right is not None

    def parent_node(self, key): #Return the parent node of the node with the given key.
        current = self.root
        parent = None

        while current is not None:
            if key == current.key:
                return parent
            parent = current
            if key < current.key:
                current = current.left
            else:
                current = current.right

        return None

    def total_leaf_nodes(self, node): #Returns the total number of leaf nodes in the subtree.
        if node is None:
            return 0
        if node.left is None and node.right is None:
            return 1
        return self.total_leaf_nodes(node.left) + self.total_leaf_nodes(node.right)

    def total_nonleaf_nodes(self): #Return total number of non-leaf nodes in the tree.
        return self._count_nonleaf(self.root)

    def _count_nonleaf(self, node):
        if node is None:
            return 0
        if node.left is None and node.right is None:
            return 0
        return 1 + self._count_nonleaf(node.left) + self._count_nonleaf(node.right)

    def get_max(self): #Return the maximum value in the BST.
        current = self.root
        if current is None:
            return None
        while current.right is not None:
            current = current.right
        return current.key

    def get_min(self): #Return the minimum value in the BST.
        current = self.root
        if current is None:
            return None
        while current.left is not None:
            current = current.left
        return current.key

    def breadth_first(self):  #Breadth-first traversal printing level by level.
        if self.root is None:
            print("Tree is empty.")
            return

        queue = deque([self.root])

        while queue:
            current = queue.popleft()
            print(current.key, end=" ")

            if current.left:
                queue.append(current.left)
            if current.right:
                queue.append(current.right)

        print()  
