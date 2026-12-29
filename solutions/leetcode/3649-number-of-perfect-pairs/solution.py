class Solution:
    def perfectPairs(self, nums):
        values = sorted(map(abs,nums))
        left = total = 0
        for i,x in enumerate(values):
            while 2*values[left]<x:
                left += 1
            total += i-left
        return total
