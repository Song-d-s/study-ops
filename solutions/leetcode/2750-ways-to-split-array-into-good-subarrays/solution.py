class Solution:
    def numberOfGoodSubarraySplits(self, nums):
        prev = -1
        ways = 1
        for i,x in enumerate(nums):
            if x:
                if prev>=0:
                    ways = ways*(i-prev)%1000000007
                prev = i
        return ways if prev>=0 else 0
