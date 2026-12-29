class Solution:
    def findKDistantIndices(self, nums, key, k):
        result = []
        start = 0
        for i,x in enumerate(nums):
            if x == key:
                end = min(len(nums),i+k+1)
                result.extend(range(max(start,i-k),end))
                start = end
        return result
