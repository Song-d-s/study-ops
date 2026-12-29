class Solution:
    def maxLength(self, nums):
        from math import gcd,lcm
        best = 0
        for i in range(len(nums)):
            product, g, multiple = 1,0,1
            for j in range(i,len(nums)):
                x = nums[j]
                product *= x
                g = gcd(g,x)
                multiple = lcm(multiple,x)
                if product == g*multiple:
                    best = max(best,j-i+1)
        return best
