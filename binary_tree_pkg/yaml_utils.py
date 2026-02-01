import yaml
from .node import Node
from .tree_utils import insert_bst

def build_tree_from_yaml(file_path):
    """
    Reads any YAML file and converts it into a Binary Search Tree (BST).
    Supports:
    - Structured YAML (value / left / right)
    - List-based YAML
    """
    with open(file_path, 'r') as f:
        data = yaml.safe_load(f)

    if data is None:
        return None

    values = []

    # Case 1: YAML is a list
    if isinstance(data, list):
        values = [int(v) for v in data]

    # Case 2: YAML is structured
    elif isinstance(data, dict):
        _extract_values(data, values)

    else:
        return None

    root = None
    for val in values:
        if root is None:
            root = Node(val)
        else:
            insert_bst(root, val)

    return root

def _extract_values(node_dict, values):
    if not node_dict or 'value' not in node_dict:
        return

    values.append(int(node_dict['value']))


    if 'left' in node_dict:
        _extract_values(node_dict['left'], values)

    if 'right' in node_dict:
        _extract_values(node_dict['right'], values)



def tree_to_yaml(root, file_path):
    """
    Writes the data in a binary tree into a YAML file.
    """
    data = _node_to_dict(root)
    with open(file_path, 'w') as f:
        yaml.dump(data, f, default_flow_style=False, sort_keys=False)

def _node_to_dict(node):
    if node is None:
        return None
    
    data = {'value': node.value}
    
    if node.left:
        data['left'] = _node_to_dict(node.left)
    
    if node.right:
        data['right'] = _node_to_dict(node.right)
        
    return data