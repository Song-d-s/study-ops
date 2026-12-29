class Solution:
    def minCount(self, arr):
        dp = {(0,101):0}
        for x in arr:
            new = {}
            for (a,b),v in dp.items():
                if x>a and new.get((x,b),0)<=v: new[x,b]=v+1
                if x<b and new.get((a,x),0)<=v: new[a,x]=v+1
            for key,v in new.items():
                if dp.get(key,0)<v: dp[key]=v
        return len(arr)-max(dp.values())
