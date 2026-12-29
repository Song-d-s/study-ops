class Solution:
    def numTeams(self,rating):
        ans=0
        for i,x in enumerate(rating):
            a=sum(y<x for y in rating[:i])
            b=sum(y>x for y in rating[i+1:])
            ans+=a*b+(i-a)*(len(rating)-i-1-b)
        return ans
