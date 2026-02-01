# Binary Search Tree Utility (YAML + Visualization)

This project is a Python-based utility for working with Binary Search
Trees (BSTs). It allows you to create, modify, visualize, and store
binary search trees using simple YAML files and command-line scripts.

------------------------------------------------------------------------

## Features

-   Create a Binary Search Tree from values
-   Load a tree from a YAML file
-   Export a tree back to YAML
-   Print the tree structure in the terminal
-   Generate a visual image of the tree using Graphviz
-   Insert and delete nodes following BST rules
-   Convert a BST to a sorted list and rebuild a balanced tree

------------------------------------------------------------------------

## Project Structure

    binary_tree_project/
    │
    ├── binary_tree_pkg/
    │   ├── __init__.py
    │   ├── node.py
    │   ├── tree_utils.py
    │   └── yaml_utils.py
    │
    ├── scripts/
    │   ├── convert_tree.py
    │   └── modify_tree.py
    │
    ├── setup.py
    └── README.md

------------------------------------------------------------------------

## YAML File Format

### List-based YAML

    - 10
    - 5
    - 20
    - 3
    - 7

### Structured YAML

    value: 10
    left:
      value: 5
      left:
        value: 3
      right:
        value: 7
    right:
      value: 20

------------------------------------------------------------------------
## How to Run this program a demo Video explanation :

Google Drive Link = https://drive.google.com/file/d/175Id30F9KxCsRDR1WB7DISohYhmDOIn6/view



## How to Run :


## Setup (Virtual Environment)

Follow these steps before running the scripts.


**Step 1: Create a virtual environment**

    python -m venv venv


**Step 2: Activate the virtual environment**

    venv\Scripts\activate


**Step3 : Install the requirements**

-   Python 3.8 or higher
-   PyYAML
-   Graphviz
-   graphviz (Python package)


Install dependencies:

    pip install pyyaml graphviz

    pip install -r requirements.txt


Make sure Graphviz is installed on your system and added to PATH.


**Step 3: Move to the scripts directory**

    cd scripts


### Convert YAML to Binary Tree and Binary Tree to YAML

Run the following command:

    python convert_tree.py


This script handles:
- Conversion of YAML to Binary Search Tree
- Conversion of Binary Search Tree back to YAML
- Tree visualization

---

### Insert or Delete Nodes in an Existing Tree

Run:
    
    python modify_tree.py


During execution:
1. Enter the YAML file name you want to modify
2. Choose whether you want to insert or delete a node
3. Enter the value for insertion or deletion
4. The updated tree is saved automatically

---

Follow the prompts to load, visualize, or export a binary search tree.

------------------------------------------------------------------------

## Tree Visualization

The tool can generate a PNG image of the tree using Graphviz. Nodes are
displayed as circles with clear left and right connections.

------------------------------------------------------------------------

## Use Cases

-   Learning Binary Search Trees
-   Practicing recursion and tree traversal
-   Understanding YAML-based data storage
-   Educational demos and small projects

------------------------------------------------------------------------

## License

This project is free to use for learning and experimentation.
