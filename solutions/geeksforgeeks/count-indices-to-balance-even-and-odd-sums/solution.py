class Solution:
    def cntWays(self, arr):
        right=sum(arr[::2])-sum(arr[1::2])
        left=ans=0
        for i,x in enumerate(arr):
            if i%2: x=-x
            right-=x
            if left==right: ans+=1
            left+=x
        return ans
