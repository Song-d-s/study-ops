class Solution:
    def missingRange(self, arr, low, high):
        seen = set(arr)
        return [x for x in range(low,high+1) if x not in seen]
