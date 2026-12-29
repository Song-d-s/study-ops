class Solution:
    def findLatestStep(self,arr,m):
        lengths=[0]*(len(arr)+2)
        ans=-1
        count=0
        for i,x in enumerate(arr,1):
            l,r=lengths[x-1],lengths[x+1]
            v=l+r+1
            count+=(v==m)-(l==m)-(r==m)
            lengths[x-l]=lengths[x+r]=v
            if count: ans=i
        return ans
