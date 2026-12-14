"""
Definition for Node
class Node:
    def __init__(self, val):
        self.right = None
        self.data = val
        self.left = None
"""


# TC=O(h)  SC=O(1)
class Solution:
    def findCeil(self, root, x):
        # code here
        temp = root
        ans = -1
        while temp != None:
            if temp.data == x:
                return temp.data
            elif x < temp.data:
                ans = temp.data
                temp = temp.left
            else:
                temp = temp.right
        return ans
