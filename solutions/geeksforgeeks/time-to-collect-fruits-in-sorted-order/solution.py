class Solution:
    def minTime(self, locations, types):
        groups = {}
        for x,t in zip(locations,types):
            groups.setdefault(t,[]).append(x)
        a=b=l=r=0
        for t in sorted(groups):
            x,y = min(groups[t]),max(groups[t])
            left = min(a+abs(l-y),b+abs(r-y))+y-x
            right = min(a+abs(l-x),b+abs(r-x))+y-x
            a,b,l,r = left,right,x,y
        return min(a+abs(l),b+abs(r))%1000000007
