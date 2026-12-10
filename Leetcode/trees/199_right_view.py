# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# Brute Force - using BFS
# TC=O(N)  SC=O(N+N)


class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        return self.reverse_postorder(root, 0, [])

    """def right_view(self,node):
        if node==None:
            return []
        queue=deque()
        queue.append(node)
        ans=[]
        while queue:
            level=[]
            for i in range(len(queue)):
                e=queue.popleft()
                level.append(e.val)
                if e.left!=None:
                    queue.append(e.left)
                if e.right!=None:
                    queue.append(e.right)
            ans.append(level[-1])
        return ans"""

    # Optimal Sol - using DFS
    # TC=O(N)  SC=O(H) stackspace
    def reverse_postorder(self, node, level, ans):
        if node == None:
            return []
        if len(ans) == level:
            ans.append(node.val)
        if node.right:
            self.reverse_postorder(node.right, level + 1, ans)
        if node.left:
            self.reverse_postorder(node.left, level + 1, ans)
        return ans
