class Solution:
    def minOperations(self, arr):
        return len(set(arr) - {0})
