class Solution:
    def findKthMissing(self, a, b, k):
        seen = set(b)
        for x in a:
            if x not in seen:
                k -= 1
                if not k: return x
        return -1
