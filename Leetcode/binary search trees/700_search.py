# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
# TC=O(log n)  SC=O(1)
class Solution:
    def searchBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        return self.search_bst(root, val)

    def search_bst(self, node, val):
        if node == None:
            return None
        if node.val == val:
            return node
        if val < node.val:
            return self.search_bst(node.left, val)
        else:
            return self.search_bst(node.right, val)
        return None
