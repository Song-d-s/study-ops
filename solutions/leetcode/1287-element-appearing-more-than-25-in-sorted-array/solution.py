class Solution:
    def findSpecialInteger(self, arr):
        span = len(arr) // 4
        for i in range(len(arr) - span):
            if arr[i] == arr[i+span]:
                return arr[i]
