class Solution:
    def distinctDifferenceArray(self, nums):
        from collections import Counter
        suffix = Counter(nums)
        prefix = set()
        result = []
        for x in nums:
            prefix.add(x)
            suffix[x] -= 1
            if not suffix[x]:
                del suffix[x]
            result.append(len(prefix) - len(suffix))
        return result
