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



# import graphviz
# from .node import Node

# # ... (Keep your existing print_tree, add_node_by_path, etc. functions here) ...

# def export_tree_image(root, filename="tree_output"):
#     """
#     Generates an image file (PNG) of the binary tree.
#     Edges are labeled 'L' and 'R' to distinguish left and right children.
#     """
#     if root is None:
#         print("Tree is empty, nothing to visualize.")
#         return

#     # Create a directed graph
#     dot = graphviz.Digraph(comment='Binary Tree')
#     dot.attr(rankdir='TB')  # Top to Bottom layout

#     def _add_nodes_edges(node):
#         # Use the unique memory address (id) as the node ID 
#         # so duplicate values (like two 5s) don't get merged.
#         node_id = str(id(node))
        
#         # Create the node visual
#         dot.node(node_id, str(node.value), shape='circle')

#         # Process Left Child
#         if node.left:
#             left_id = str(id(node.left))
#             _add_nodes_edges(node.left)
#             dot.edge(node_id, left_id, label="L") # Label connection as Left
        
#         # Process Right Child
#         if node.right:
#             right_id = str(id(node.right))
#             _add_nodes_edges(node.right)
#             dot.edge(node_id, right_id, label="R") # Label connection as Right

#     # Start recursion
#     _add_nodes_edges(root)

#     # Render the file (creates tree_output.png)
#     try:
#         output_path = dot.render(filename, format='png', view=True)
#         print(f"Tree image generated at: {output_path}")
#     except graphviz.backend.ExecutableNotFound:
#         print("Error: Graphviz executable not found. Please install Graphviz on your system.")

# def print_tree(node, prefix="Root:", is_left=None):
#     """
#     Prints the binary tree in the format specified in the screening task.
#     """
#     if node is None:
#         return

#     # Determine the prefix based on relationship to parent
#     if is_left is None:
#         current_prefix = "Root:"
#     elif is_left:
#         current_prefix = "L---"
#     else:
#         current_prefix = "R---"
    
#     # If it's the root, we print with "Root:", otherwise just the connection
#     if is_left is None:
#         print(f"{current_prefix}{node.value}")
#     else:
#         print(f"{current_prefix}{node.value}")

#     # Recursively print children
#     # Note: The PDF output suggests a Pre-order traversal (Root, Left, Right)
#     if node.left:
#         print_tree(node.left, prefix="L---", is_left=True)
#     elif node.right: 
#         # Requirement [cite: 123] shows "L---None" if left is missing but right exists
#         print("L---None")
        
#     if node.right:
#         print_tree(node.right, prefix="R---", is_left=False)

# def add_node_by_path(root, path, value):
#     """
#     Adds a node at a specific location defined by a string path (e.g., "LR").
#     """
#     current = root
#     # Navigate to the parent of the target node
#     for char in path[:-1]:
#         if char == "L":
#             if current.left is None:
#                 # Create intermediate node if it doesn't exist (optional safety)
#                 return 
#             current = current.left
#         elif char == "R":
#             if current.right is None:
#                 return
#             current = current.right
    
#     # Set the final node
#     direction = path[-1]
#     if direction == "L":
#         current.left = Node(value)
#     elif direction == "R":
#         current.right = Node(value)

# def delete_node(root, value):
#     """
#     Deletes a node with the specific value. 
#     (Standard BST deletion logic, replacing with inorder successor if needed).
#     """
#     if root is None:
#         return root

#     if value == root.value:
#         # Node to delete found
#         if root.left is None:
#             return root.right
#         elif root.right is None:
#             return root.left
        
#         # Node with two children: Get the inorder successor (smallest in the right subtree)
#         temp = _min_value_node(root.right)
#         root.value = temp.value
#         root.right = delete_node(root.right, temp.value)
#         return root
        
#     # Search for the node
#     # Since this isn't strictly a sorted BST in the prompt, we search both sides
#     # However, standard deletion usually implies BST logic. 
#     # For a generic binary tree, we'll traverse to find it.
    
#     # Recursive search/delete is complex for generic trees without parent pointers.
#     # We will implement a simple recursive removal assuming structural integrity isn't strict.
#     if root.left:
#         root.left = delete_node(root.left, value)
#     if root.right:
#         root.right = delete_node(root.right, value)
        
#     return root

# def _min_value_node(node):
#     current = node
#     while current.left is not None:
#         current = current.left
#     return current

# def edit_node(root, old_value, new_value):
#     """Finds a node with old_value and updates it to new_value."""
#     if root is None:
#         return False
    
#     if root.value == old_value:
#         root.value = new_value
#         return True
    
#     found = edit_node(root.left, old_value, new_value)
#     if not found:
#         found = edit_node(root.right, old_value, new_value)
    
#     return found