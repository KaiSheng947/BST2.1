class Node:
    """Implements the Node class for a Binary Search Tree (BST)"""
    def __init__(self, key: int):
        self.left = None
        self.right = None
        self.key = key

class BinarySearchTree:
    """Implements the BinarySearchTree class"""
    def __init__(self):
        # Initially, the BST is empty (no root node)
        self.root = None
        
    def is_empty(self) -> bool:
        """Returns True if the BST is empty, otherwise False"""
        return self.root is None
    
    def insert(self, key: int) -> None:
        """Inserts a new node with the given key into the BST in sorted order"""
        # Create a new node containing the given key
        newNode = Node(key)
        
        # If the tree is empty, the new node becomes the root
        if self.is_empty():
            self.root = newNode
        else:
            # Otherwise, traverse the tree to find the correct insertion point
            current = self.root
            parent = None

            # Continue searching until an empty position is found
            while current:
                parent = current  # Keep track of the parent node
                
                # If key already exists, raise an exception (no duplicates allowed)
                if key == current.key:
                    raise Exception('Key already exists!')
                # If key is smaller, move to the left subtree
                elif key < current.key:
                    current = current.left
                # Otherwise, move to the right subtree
                else:
                    current = current.right

            # Insert the new node as a left or right child of the parent
            if key < parent.key:
                parent.left = newNode
            else:
                parent.right = newNode
    
    def search(self, key: int) -> bool:
        """Searches for a key in the BST. Returns True if found, otherwise False"""
        # Start the search from the root node
        current = self.root
        
        # Traverse the tree until the key is found or a leaf is reached
        while current:
            # If the current node matches the key, the key is found
            if key == current.key:
                return True
            # If the key is smaller, move to the left subtree
            elif key < current.key:
                current = current.left
            # Otherwise, move to the right subtree
            else:
                current = current.right
                
        # If traversal ends without finding the key, return False
        return False
    
    # Add your traversal code below   
    def preorder(self, node: Node) -> list:
        """
        (Recursive Implementation)
        traverses the tree and returns a list of items in pre-order format
        """
        pass
    
    def inorder(self, node: Node) -> list:
        """
        (Recursive Implementation)
        traverses the tree and returns a list of items in in-order format
        """
        pass

    def postorder(self, node: Node) -> list:
        """
        (Recursive Implementation)
        traverses the tree and returns a list of items in post-order format
        """
        pass
        