# BST Tree

class Node:
    """Represents a single node in the BST."""
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:
    """Represents the Binary Search Tree."""

    def __init__(self):
        self.root = None
        self.size = 0

    def insert_node(self, key):
        """Insert a new key into the BST."""
        self.root = self.insert_recursive(self.root, key)

    def insert_recursive(self, root, key):
        """Helper function to perform insertion."""
        if root is None:
            self.size += 1
            return Node(key)

        # Avoid duplicate values
        if key == root.key:
            return root

        if key < root.key:
            root.left = self.insert_recursive(root.left, key)
        else:
            root.right = self.insert_recursive(root.right, key)

        return root

    def search(self, key):
        """Search a node in the tree."""
        return self.search_recursive(self.root, key)

    def search_recursive(self, root, key):
        """Helper method in the search tree."""
        if root is None or root.key == key:
            return root

        if key > root.key:
            return self.search_recursive(root.right, key)

        return self.search_recursive(root.left, key)

    def inorder_traversal(self):
        """Traverse left → root → right."""
        self.inorder_traversal_recursive(self.root)

    def inorder_traversal_recursive(self, node):
        if node is None:
            return
        self.inorder_traversal_recursive(node.left)
        print(f"{node.key}", end=" ")
        self.inorder_traversal_recursive(node.right)

    def preorder_traversal(self):
        """Traverse root → left → right."""
        self.preorder_traversal_recursive(self.root)

    def preorder_traversal_recursive(self, node):
        if node is None:
            return
        print(f"{node.key}", end=" ")
        self.preorder_traversal_recursive(node.left)
        self.preorder_traversal_recursive(node.right)

    def postorder_traversal(self):
        """Traverse left → right → root."""
        self.postorder_traversal_recursive(self.root)

    def postorder_traversal_recursive(self, node):
        if node is None:
            return
        self.postorder_traversal_recursive(node.left)
        self.postorder_traversal_recursive(node.right)
        print(f"{node.key}", end=" ")

    def find_min_node(self, node):
        """Finds the node with the minimum key in a subtree."""
        current_node = node
        while current_node.left is not None:
            current_node = current_node.left
        return current_node

    def delete_node(self, key_to_delete):
        """Initiates node deletion from the BST."""
        self.root = self.delete_recursive(self.root, key_to_delete)

    def delete_recursive(self, root, key_to_delete):
        """Recursively deletes a node and returns new subtree root."""
        if root is None:
            return root

        if key_to_delete < root.key:
            root.left = self.delete_recursive(root.left, key_to_delete)
        elif key_to_delete > root.key:
            root.right = self.delete_recursive(root.right, key_to_delete)
        else:
            # Case 1: No child OR Case 2: One child
            if root.left is None:
                temp_node = root.right
                root = None
                return temp_node
            elif root.right is None:
                temp_node = root.left
                root = None
                return temp_node

            # Case 3: Two children
            successor_node = self.find_min_node(root.right)
            root.key = successor_node.key
            root.right = self.delete_recursive(root.right, successor_node.key)

        return root

    def get_size(self):
        """Return the size of the tree."""
        return self.size

    def path(self, key):
        """Return a path from the root to a specific node."""
        lst = []
        current = self.root
        while current is not None:
            lst.append(current)
            if key < current.key:
                current = current.left
            elif key > current.key:
                current = current.right
            else:
                break
        return lst

    def is_empty(self):
        """Return True if the tree is empty."""
        return self.size == 0

    def clear(self):
        """Remove all nodes from the tree."""
        self.root = None
        self.size = 0

    def get_root(self):
        """Return the root of the tree."""
        return self.root


# Test BST locally
if __name__ == "__main__":
    bst = BST()
    nodes = [50, 30, 20, 40, 70, 60, 80]

    for value in nodes:
        bst.insert_node(value)

    print("\n--- BST Traversal ---")
    print("In-order traversal (expected: 20 30 40 50 60 70 80):")
    bst.inorder_traversal()

    print("\nPre-order traversal (expected: 50 30 20 40 70 60 80):")
    bst.preorder_traversal()

    print("\nPost-order traversal (expected: 20 40 30 60 80 70 50):")
    bst.postorder_traversal()

    print("\n\n--- Searching for elements ---")
    print("Searching for 40:", bst.search(40))
    print("Searching for 90:", bst.search(90))
    print("Searching for 50:", bst.search(50))

    print("\n--- Deleting elements ---")
    print("Deleting 20...")
    bst.delete_node(20)
    bst.inorder_traversal()

    print("\nDeleting 70...")
    bst.delete_node(70)
    bst.inorder_traversal()

    print("\nDeleting 50...")
    bst.delete_node(50)
    bst.inorder_traversal()

    print("\nDeleting 99...")
    bst.delete_node(99)
    bst.inorder_traversal()
