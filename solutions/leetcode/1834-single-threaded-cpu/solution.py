class Solution:
    def getOrder(self,tasks):
        from heapq import heappush,heappop
        tasks=sorted((a,b,i) for i,(a,b) in enumerate(tasks))
        h=[]
        i=t=0
        ans=[]
        while h or i<len(tasks):
            if not h: t=max(t,tasks[i][0])
            while i<len(tasks) and tasks[i][0]<=t:
                heappush(h,tasks[i][1:])
                i+=1
            cost,j=heappop(h)
            t+=cost
            ans.append(j)
        return ans
