class Solution:
    def sumOfThree(self, num):
        mid,r = divmod(num,3)
        return [] if r else [mid-1,mid,mid+1]
