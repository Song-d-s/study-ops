class Solution:
    def smallestEquivalentString(self,s1,s2,baseStr):
        p={}
        def find(x):
            p.setdefault(x,x)
            if x!=p[x]: p[x]=find(p[x])
            return p[x]
        for a,b in zip(s1,s2):
            x,y=find(a),find(b)
            p[max(x,y)]=min(x,y)
        return ''.join(map(find,baseStr))
