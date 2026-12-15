'''
Definition for Node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''
# TC=O(h)  SC=O(1)
class Solution:
    def findMaxFork(self, root, k):
        #code here
        temp=root
        ans=-1
        while temp!=None:
            if temp.data==k:
                return temp.data
            elif k>temp.data:
                ans=temp.data
                temp=temp.right
            else:
                temp=temp.left
        return ans