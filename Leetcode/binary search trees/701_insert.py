# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        temp=root
        q=None
        new_node=TreeNode(val)
        if temp==None:
            root=new_node
            return root
        while temp!=None:
            q=temp
            if val<temp.val:
                temp=temp.left
            else:
                temp=temp.right
        if val<q.val:
            q.left=new_node
        else:
            q.right=new_node
        return root
        
        