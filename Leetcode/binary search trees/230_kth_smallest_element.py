# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
# TC=O(n)  SC=O(n)+O(n)  stackspace + ans
"""class Solution:
def kthSmallest(self, root: TreeNode | None, k: int) -> int:
    self.ans=[]
    a=self.inorder(root,self.ans)
    return a[k-1]
def inorder(self,node,ans):
    if node==None:
        return
    self.inorder(node.left,self.ans)
    self.ans.append(node.val)
    self.inorder(node.right,self.ans)
    return ans"""

# TC=O(n)  SC=O(n)
"""class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        self.count=0
        return self.inorder(root,self.count,k)
    def inorder(self,node,count,k):
        if node==None:
            return
        left= self.inorder(node.left,self.count,k)
        if left is not None:
            return left
        self.count+=1
        if self.count==k:
            return node.val
        return self.inorder(node.right,self.count,k)"""


# TC=O(n)  SC=O(1)
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        count = 0
        curr = root
        while curr != None:
            if curr.left is None:
                count += 1
                if count == k:
                    return curr.val
                curr = curr.right
            else:
                pred = curr.left
                while pred.right is not None and pred.right is not curr:
                    pred = pred.right
                if pred.right == None:
                    pred.right = curr
                    curr = curr.left
                else:
                    pred.right = None
                    count += 1
                    if count == k:
                        return curr.val
                    curr = curr.right
