class Solution:
    def sumExists(self, arr, sum):
        seen = set()
        for x in arr:
            if sum-x in seen:
                return True
            seen.add(x)
        return False
