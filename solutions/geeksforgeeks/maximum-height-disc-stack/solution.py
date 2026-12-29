class Solution:
    def maxStackHeight(self, r, h):
        tree=[0]*1001
        ans=0
        for radius,height in sorted(zip(r,h),key=lambda p:(p[0],-p[1])):
            i=height-1
            best=0
            while i:
                best=max(best,tree[i])
                i-=i&-i
            best+=height
            ans=max(ans,best)
            i=height
            while i<=1000:
                tree[i]=max(tree[i],best)
                i+=i&-i
        return ans
