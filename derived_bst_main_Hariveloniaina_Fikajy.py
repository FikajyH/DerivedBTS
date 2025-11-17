
# Fikajy Hariveloniaina
# Date: 2025-11-16
# Description: Testing the Derived_BST class.
    


from derived_bst import Derived_BST

def main():
    tree = Derived_BST()

    print("Program Output:")
    values = [12, 5, 46, 80, 30, 2, 56, 25, 10]

    # Insert nodes
    for v in values:
        tree.insert_node(v)
        print(f"Node {v} has been added to the tree")

    # Insert 37 as required in instructions
    tree.insert_node(37)
    print("Node 37 has been added to the tree")

    print("\nBreadth-First Traversal:")
    tree.breadth_first()

    print("\nMinimum value:", tree.get_min())
    print("Maximum value:", tree.get_max())

    print("\nTotal leaf nodes:", tree.total_leaf_nodes(tree.root))
    print("Total non-leaf nodes:", tree.total_nonleaf_nodes())

    # Test is_leaf() and is_branch()
    print("\nNode 2 is leaf:", tree.is_leaf(2))
    print("Node 12 is branch:", tree.is_branch(12))

    # Test parent_node()
    parent = tree.parent_node(30)
    if parent:
        print(f"Parent of 30 is: {parent.key}")
    else:
        print("Parent not found.")

if __name__ == "__main__":
    main()
