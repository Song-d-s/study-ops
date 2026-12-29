class Solution:
    def minOperations(self, nums, k):
        needed = set(range(1,k+1))
        for i,x in enumerate(reversed(nums),1):
            needed.discard(x)
            if not needed:
                return i
