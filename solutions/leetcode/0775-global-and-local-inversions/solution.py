class Solution:
    def isIdealPermutation(self,nums):
        return all(abs(i-x)<=1 for i,x in enumerate(nums))
