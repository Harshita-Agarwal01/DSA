"""
Definition for Node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
"""


# TC=O(logn) general height of BST  SC=O(1)
class Solution:
    def minValue(self, root):
        # code here
        temp = root
        if temp == None:
            return -1
        while temp.left != None:
            temp = temp.left
        return temp.data
