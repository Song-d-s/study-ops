class Solution:
    def minimumOperations(self, nums):
        from collections import Counter
        even = Counter(nums[::2]).most_common(2)+[(None,0)]
        odd = Counter(nums[1::2]).most_common(2)+[(None,0)]
        return len(nums)-max(a+b for x,a in even for y,b in odd if x!=y)
