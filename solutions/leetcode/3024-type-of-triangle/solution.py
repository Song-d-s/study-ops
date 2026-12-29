class Solution:
    def triangleType(self, nums):
        a,b,c = sorted(nums)
        if a+b <= c:
            return 'none'
        if a == c:
            return 'equilateral'
        return 'isosceles' if a == b or b == c else 'scalene'
