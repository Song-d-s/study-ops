class Solution:
    def maxSub(self, arr, m):
        p=0
        order=[]
        for i,x in enumerate(arr):
            p=(p+x)%m
            order.append((p,i))
        order.sort()
        ans=order[-1][0]
        for (a,i),(b,j) in zip(order,order[1:]):
            if i>j: ans=max(ans,m+a-b)
        return ans
