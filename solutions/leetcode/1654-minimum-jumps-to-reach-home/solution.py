class Solution:
    def minimumJumps(self,forbidden,a,b,x):
        from collections import deque
        stop=max(x,max(forbidden,default=0))+a+b
        blocked=set(forbidden)
        q=deque([(0,False,0)])
        seen={(0,False)}
        while q:
            i,back,d=q.popleft()
            if i==x: return d
            for j,v in ((i+a,False),(i-b,True)):
                if v and back: continue
                if 0<=j<=stop and j not in blocked and (j,v) not in seen:
                    seen.add((j,v))
                    q.append((j,v,d+1))
        return -1
