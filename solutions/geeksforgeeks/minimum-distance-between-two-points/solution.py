class Solution:
    def minDistance(self, points):
        from random import shuffle
        a=points[:]
        shuffle(a)
        d=1e14
        scale=d**0.5
        g={}
        for i,(x,y) in enumerate(a):
            u,v=x//scale,y//scale
            for j in (u-1,u,u+1):
                for k in (v-1,v,v+1):
                    for r,s in g.get((j,k),()):
                        z=(x-r)**2+(y-s)**2
                        if z<d: d=z
            if not d: return 0.0
            if d*4<scale*scale:
                scale=d**0.5
                g={}
                for r,s in a[:i]: g.setdefault((r//scale,s//scale),[]).append((r,s))
            g.setdefault((x//scale,y//scale),[]).append((x,y))
        return round(d**0.5,6)
