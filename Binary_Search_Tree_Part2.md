## Data Structures - Binary Search Tree (Part 2)

## Binary Search Tree - Traversal

Last lesson we looked at the partial implementation of a binary search tree, namely how to insert nodes and search for keys within the BST.

Today, we'll be looking at how to traverse (walk) the BST. 

<i>Hint: It would be easier and more natural to do this in a recursive manner.</i>

<img width="653" height="211" alt="Annotation 2022-07-27 133621" src="https://gist.github.com/user-attachments/assets/4b706b77-f04d-461a-8868-f620f3bc23eb" />

The following are three different ways that a BST can be traversed:

**pre-order** traversal:	[17, 5, 2, 1, 3, 11, 7, 13, 31, 23, 19, 29, 41, 37, 43]

**in-order** traversal:	[1, 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]

**post-order** traversal:	[1, 3, 2, 7, 13, 11, 5, 19, 29, 23, 37, 43, 41, 31, 17]

**<ins>Pre-order traversal</ins>**

Pre-order traversal is used in cases where the BST needs to be traversed root-first. Nodes are traversed in **root-left-right** order.

**Algorithm**
1. Start with the (sub-tree) root key
2. If left child node is a subtree, traverse the subtree pre-order
3. If right child node is a subtree, traverse the subtree pre-order

**<ins>In-order traversal</ins>**

In-order traversal is used in cases where the nodes of the BST need to be iterated in sorted order. Nodes are traversed in **left-root-right** order.

**Algorithm**
1. If left child node has subtree, traverse the subtree in-order
2. Append the root key
3. If right child node has subtree, traverse the subtree in-order

**<ins>Post-order traversal</ins>**

Post-order traversal is used in cases where the nodes of the BST need to be iterated child-first, starting from the leaves. Nodes are traversed in **left-right-root** order.

**Algorithm**
1. If left child node has subtree, traverse the subtree post-order
2. If right child node has subtree, traverse the subtree post-order
Append the root key

<img width="872" height="582" alt="Binary_tree_traversal" src="https://gist.github.com/user-attachments/assets/f7f63d32-2ab7-4f06-ae25-9fd5d26bb991" />

## BST Traversal Implementation

Reference:
[Tree Notes](https://docs.google.com/document/d/16J_UDaYjGg0JrcdQ68IJH_9kIx_jFvlabJIxJSCqoZc/edit?tab=t.0)

In your pairs, your task is to **add** the following **traversal methods to** the **given BSTree class**:
- `preorder(node)` takes in a `node`, traverses the tree and returns a `list of keys` in pre-order format
- `inorder(node)` takes in a `node`, traverses the tree and returns a `list of keys` in in-order format
- `postorder(node)` takes in a `node`, traverses the tree and returns a `list of keys` in post-order format

**Questions:**
1. How would you call the above traversal method in each instance?
2. What would you pass as the node value?

<i>**A Sample Implementation for the BST (without the traversal) is provided**</i>

<i>**Remember to add your docstrings and appropriate function annotations**</i>

## Application
There are several uses for Binary Search Trees, such as:

- Sorting (In-Order Traversal)
- Network Router's Routing Tables
- Decision Trees
- Huffman Coding Algorithm
- Searching Algorithm
- Managing Virtual Memory Areas (VMAs)
- Evaluating Arithmetic Expressions
- Manipulate hierarchical data
etc...

## Conclusion
Binary Search Trees may appear a little confusing at first but the only way to get the hang of it is to keep practicing. That’s it for this tutorial. Happy Pythoning!