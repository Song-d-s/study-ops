class Solution:
    def minOperations(self, arr):
        from bisect import bisect_right
        tails=[]
        for i,x in enumerate(arr):
            x-=i
            j=bisect_right(tails,x)
            if j==len(tails): tails.append(x)
            else: tails[j]=x
        return len(arr)-len(tails)
