#!/usr/bin/env python3
"""Tree sort — sort using BST inorder traversal."""
import sys, random
class Node:
    def __init__(self, val): self.val = val; self.left = self.right = None
def insert(root, val):
    if not root: return Node(val)
    if val < root.val: root.left = insert(root.left, val)
    else: root.right = insert(root.right, val)
    return root
def inorder(root):
    if not root: return []
    return inorder(root.left) + [root.val] + inorder(root.right)
def tree_sort(arr):
    root = None
    for x in arr: root = insert(root, x)
    return inorder(root)
if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    arr = random.sample(range(n*5), n)
    print(f"Input:  {arr[:15]}")
    result = tree_sort(arr)
    print(f"Sorted: {result[:15]}")
