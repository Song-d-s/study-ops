class Solution:
    def robotSim(self,commands,obstacles):
        blocked=set(map(tuple,obstacles))
        dirs=[(0,1),(1,0),(0,-1),(-1,0)]
        x=y=d=ans=0
        for c in commands:
            if c<0:
                d=(d+(1 if c==-1 else -1))%4
                continue
            a,b=dirs[d]
            for _ in range(c):
                if (x+a,y+b) in blocked: break
                x+=a
                y+=b
            ans=max(ans,x*x+y*y)
        return ans
