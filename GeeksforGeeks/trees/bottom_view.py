"""
Definition for Node
class Node:
    def __init__(self, val):
        self.data = val
        self.right = None
        self.left = None
"""


# TC= O(n + nlogn + n)
# SC= O(n+n)
class Solution:
    def bottomView(self, root):
        # code here
        return self.bottom_view(root)

    def bottom_view(self, node):
        if node == None:
            return []
        ans = []
        res = dict()
        queue = deque()
        res[0] = node.data
        queue.append((node, 0))
        while queue:
            e, l = queue.popleft()
            if e.left != None:
                res[l - 1] = e.left.data
                queue.append((e.left, l - 1))
            if e.right != None:
                res[l + 1] = e.right.data
                queue.append((e.right, l + 1))
        for value in sorted(res.items()):
            ans.append(value[1])
        return ans
