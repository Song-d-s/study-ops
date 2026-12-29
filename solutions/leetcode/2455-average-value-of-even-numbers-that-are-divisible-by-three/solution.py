class Solution:
    def averageValue(self, nums):
        multiples = [x for x in nums if x % 6 == 0]
        return sum(multiples)//len(multiples) if multiples else 0
