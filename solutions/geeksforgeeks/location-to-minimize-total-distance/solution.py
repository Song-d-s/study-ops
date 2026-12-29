class Solution:
    def findOptimumCost(self, L, points):
        from math import hypot,sqrt,fsum
        a,b,c=L
        scale=hypot(a,b)
        data=[(float(b*x-a*y),float((a*x+b*y+c)**2)) for x,y in points]
        lo,hi=min(data)[0],max(data)[0]
        t=sum(x for x,y in data)/len(data)
        for step in range(55):
            g=h=0.
            for x,y in data:
                u=t-x; q=u*u+y
                if not q: continue
                inv=1/sqrt(q)
                g+=u*inv; h+=y*inv/q
            if g>0: hi=t
            else: lo=t
            if abs(g)<1e-9 or hi-lo<1e-9: break
            z=t-g/h if h else lo
            if abs(t-z)<1e-9 and h: break
            t=z if step<9 and lo<z<hi else (lo+hi)/2
        return round(fsum(sqrt((t-x)**2+y) for x,y in data)/scale,2)
