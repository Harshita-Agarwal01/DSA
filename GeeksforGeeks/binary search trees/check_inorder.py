# TC=O(n)  SC=O(1)
class Solution:
    def doesRepresentBST(self, arr):
        # code here
        n = len(arr)
        for i in range(n - 1):
            if arr[i + 1] < arr[i]:
                return False
        return True
