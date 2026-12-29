class Solution:
    def numFactoredBinaryTrees(self,arr):
        dp={}
        for x in sorted(arr):
            total=1
            for y in dp:
                if x%y==0: total+=dp[y]*dp.get(x//y,0)
            dp[x]=total%1000000007
        return sum(dp.values())%1000000007
