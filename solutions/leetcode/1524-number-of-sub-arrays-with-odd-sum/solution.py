class Solution:
    def numOfSubarrays(self,arr):
        c=[1,0]
        parity=0
        for x in arr:
            parity^=x&1
            c[parity]+=1
        return c[0]*c[1]%1000000007
