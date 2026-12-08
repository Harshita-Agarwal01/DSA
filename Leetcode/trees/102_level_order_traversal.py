# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# TC=O(n)  SC=O(n)


class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        return self.level_order(root)

    def level_order(self, node):
        if node == None:
            return []
        result = []
        queue = deque([])
        queue.append(node)
        while len(queue) != 0:
            level = []
            n = len(queue)
            for i in range(n):
                e = queue.popleft()
                level.append(e.val)
                if e.left != None:
                    queue.append(e.left)
                if e.right != None:
                    queue.append(e.right)
            result.append(level)
        return result
