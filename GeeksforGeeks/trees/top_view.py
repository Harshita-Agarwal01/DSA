"""
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
"""


class Solution:
    def topView(self, root):
        # code here
        return self.top(root)

    def top(self, node):
        if node == None:
            return []
        ans = []
        queue = deque()
        result = dict()
        queue.append([node, 0])
        while queue:
            e, line = queue.popleft()
            if line not in result:
                result[line] = e.data
            if e.left != None:
                queue.append([e.left, line - 1])
            if e.right != None:
                queue.append([e.right, line + 1])
        for value in sorted(result.items()):
            ans.append(value[1])
        return ans
