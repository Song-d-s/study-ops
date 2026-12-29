class Solution:
    def beautySum(self,s):
        ans=0
        for i in range(len(s)):
            c={}
            for x in s[i:]:
                c[x]=c.get(x,0)+1
                ans+=max(c.values())-min(c.values())
        return ans
