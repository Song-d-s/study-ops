class Solution:
    def countPoints(self,points,queries):
        out=[]
        for a,b,r in queries:
            out.append(sum((x-a)**2+(y-b)**2<=r*r for x,y in points))
        return out
