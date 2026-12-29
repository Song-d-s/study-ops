class Solution:
    def assignTasks(self,servers,tasks):
        from heapq import heapify,heappush,heappop
        idle=[(w,i) for i,w in enumerate(servers)]
        heapify(idle)
        busy=[]
        ans=[]
        t=0
        for i,d in enumerate(tasks):
            t=max(t,i)
            if not idle: t=max(t,busy[0][0])
            while busy and busy[0][0]<=t:
                _,w,j=heappop(busy)
                heappush(idle,(w,j))
            w,j=heappop(idle)
            ans.append(j)
            heappush(busy,(t+d,w,j))
        return ans
