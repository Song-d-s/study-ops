class Solution:
    def numberOfGoodPartitions(self, nums):
        last = {x:i for i,x in enumerate(nums)}
        end = parts = 0
        for i,x in enumerate(nums):
            end = max(end,last[x])
            parts += i==end
        return pow(2,parts-1,1000000007)
