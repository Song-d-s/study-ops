class Solution:
    def minCost(self,colors,neededTime):
        ans=peak=0
        for i,x in enumerate(neededTime):
            if i and colors[i]!=colors[i-1]: peak=0
            ans+=min(peak,x)
            peak=max(peak,x)
        return ans
