from .node import Node
import graphviz

def insert_bst(root, value):
    """
    Inserts a value into the Binary Tree following BST rules:
    - Smaller values go to the LEFT.
    - Larger values go to the RIGHT.
    """
    if root is None:
        return Node(value)
    
    if value < root.value:
        if root.left is None:
            root.left = Node(value)
        else:
            insert_bst(root.left, value)
    elif value > root.value:
        if root.right is None:
            root.right = Node(value)
        else:
            insert_bst(root.right, value)
    else:
        print(f"Value {value} already exists in the tree. Skipped.")
        
    return root

def print_tree(node, prefix="Root:", is_left=None):
    """Prints the binary tree in a text-based format."""
    if node is None:
        return

    if is_left is None:
        print(f"Root:{node.value}")
    elif is_left:
        print(f"L---{node.value}")
    else:
        print(f"R---{node.value}")

    if node.left:
        print_tree(node.left, prefix="L---", is_left=True)
    elif node.right: 
        print("L---None")
        
    if node.right:
        print_tree(node.right, prefix="R---", is_left=False)

def export_tree_image(root, filename="tree_output"):
    """Generates an image file (PNG) of the binary tree."""
    if root is None:
        print("Tree is empty, nothing to visualize.")
        return

    dot = graphviz.Digraph(comment='Binary Tree')
    dot.attr(rankdir='TB') 

    def _add_nodes_edges(node):
        node_id = str(id(node))
        dot.node(node_id, str(node.value), shape='circle')

        if node.left:
            left_id = str(id(node.left))
            _add_nodes_edges(node.left)
            dot.edge(node_id, left_id, label="L")
        
        if node.right:
            right_id = str(id(node.right))
            _add_nodes_edges(node.right)
            dot.edge(node_id, right_id, label="R")

    _add_nodes_edges(root)

    try:
        output_path = dot.render(filename, format='png', view=True)
        print(f"Tree image generated at: {output_path}")
    except Exception as e:
        print(f"Graphviz error: {e}")

# Keep existing helpers just in case, but they aren't needed for BST creation
def delete_node(root, value):
    pass


def insert_node(root, value):
    """
    Insert a node into an existing Binary Search Tree.
    Returns the root after insertion.
    """
    if root is None:
        return Node(value)

    if value < root.value:
        root.left = insert_node(root.left, value)
    elif value > root.value:
        root.right = insert_node(root.right, value)
    else:
        print(f"Value {value} already exists in the tree.")

    return root

def delete_node_bst(root, value):
    """
    Delete a node from a Binary Search Tree.
    Returns the updated root.
    """
    if root is None:
        return root

    if value < root.value:
        root.left = delete_node_bst(root.left, value)

    elif value > root.value:
        root.right = delete_node_bst(root.right, value)

    else:
        # Node found
        if root.left is None:
            return root.right

        if root.right is None:
            return root.left

        # Node with two children
        min_larger_node = find_min(root.right)
        root.value = min_larger_node.value
        root.right = delete_node_bst(root.right, min_larger_node.value)

    return root


def find_min(node):
    """
    Find minimum value node in a subtree.
    """
    current = node
    while current.left is not None:
        current = current.left
    return current


def inorder_to_list(root, result=None):
    if result is None:
        result = []

    if root:
        inorder_to_list(root.left, result)
        result.append(root.value)
        inorder_to_list(root.right, result)

    return result


def build_bst_from_sorted_list(values):
    if not values:
        return None

    mid = len(values) // 2
    root = Node(values[mid])
    root.left = build_bst_from_sorted_list(values[:mid])
    root.right = build_bst_from_sorted_list(values[mid+1:])

    return root




