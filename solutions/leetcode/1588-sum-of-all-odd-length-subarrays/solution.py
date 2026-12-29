class Solution:
    def sumOddLengthSubarrays(self, arr):
        n = len(arr)
        return sum(v * (((i+1)*(n-i)+1)//2) for i,v in enumerate(arr))
