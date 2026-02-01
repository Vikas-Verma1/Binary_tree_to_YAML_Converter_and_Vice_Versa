import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from binary_tree_pkg import Node
from binary_tree_pkg.tree_utils import insert_bst, print_tree, export_tree_image
from binary_tree_pkg.yaml_utils import build_tree_from_yaml, tree_to_yaml


def construct_bst_interactive():
    print("\n--- Interactive BST Builder ---")
    root_val = input("Enter root value: ").strip()
    if not root_val:
        return None

    root = Node(int(root_val))

    while True:
        val = input("Enter next value (or 'done'): ").strip()
        if val.lower() == "done":
            break
        insert_bst(root, int(val))

    return root


def main():
    print("1. YAML → Binary Tree")
    print("2. Binary Tree → YAML")
    choice = input("Enter choice: ").strip()

    if choice == "1":
        filename = input("Enter YAML filename: ").strip()
        root = build_tree_from_yaml(filename)

    elif choice == "2":
        root = construct_bst_interactive()
        filename = input("Enter output YAML filename: ").strip()
        if not filename.endswith(".yaml"):
            filename += ".yaml"
        tree_to_yaml(root, filename)

    else:
        print("Invalid choice")
        return

    if root:
        print_tree(root)
        export_tree_image(root, filename="tree_converted")
        print("Conversion completed.")


if __name__ == "__main__":
    main()
