class Solution:
    def areConsecutives(self, arr):
        return max(arr)-min(arr)+1 == len(arr) == len(set(arr))
