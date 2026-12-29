class Solution:
    def findXSum(self, nums, k, x):
        from collections import Counter
        result = []
        for i in range(len(nums)-k+1):
            counts = Counter(nums[i:i+k])
            pairs = sorted(((v,a) for a,v in counts.items()), reverse=True)
            result.append(sum(v*a for v,a in pairs[:x]))
        return result
