import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from binary_tree_pkg.tree_utils import (
    inorder_to_list,
    build_bst_from_sorted_list,
    print_tree,
    export_tree_image
)
from binary_tree_pkg.yaml_utils import build_tree_from_yaml, tree_to_yaml


def main():
    filename = input("Enter YAML filename to modify: ").strip()

    if not os.path.exists(filename):
        print("File not found.")
        return

    # Load tree
    root = build_tree_from_yaml(filename)

    # Convert tree to sorted list
    values = inorder_to_list(root)

    # INSERT
    choice_insert = input("Do you want to insert a node? (y/n): ").lower()
    if choice_insert == 'y':
        val = int(input("Enter value to insert: "))
        if val not in values:
            values.append(val)

    # DELETE
    choice_delete = input("Do you want to delete a node? (y/n): ").lower()
    if choice_delete == 'y':
        val = int(input("Enter value to delete: "))
        if val in values:
            values.remove(val)

    # Rebuild BST
    values.sort()
    root = build_bst_from_sorted_list(values)

    print("\n--- Updated Binary Tree ---")
    print_tree(root)

    # Save
    out_file = input("Enter output YAML filename: ").strip()
    if not out_file.endswith(".yaml"):
        out_file += ".yaml"

    tree_to_yaml(root, out_file)

    # NEW IMAGE
    export_tree_image(root, filename="tree_modified")

    print("Tree updated successfully.")


if __name__ == "__main__":
    main()
