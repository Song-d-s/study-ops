class Solution:
    def maxProcessed(self, m, h, a, b):
        from heapq import heappush,heappop
        cost={}; free=set(); low=[]; high=[]; total=0; ans=[]
        for i,(v,c) in enumerate(zip(a,b)):
            cost[c]=cost.get(c,0)+v
            if c in free:
                heappush(high,(cost[c],c))
                continue
            total+=v
            heappush(low,(-cost[c],c))
            while high and high[0][0]!=cost[high[0][1]]: heappop(high)
            if high and cost[c]>high[0][0]:
                w,z=heappop(high); free.remove(z); free.add(c)
                total+=w-cost[c]
                heappush(low,(-w,z)); heappush(high,(cost[c],c))
            if total>=h:
                while low[0][1] in free or -low[0][0]!=cost[low[0][1]]: heappop(low)
                w,z=heappop(low); total+=w; free.add(z)
                heappush(high,(-w,z)); ans.append(i)
        return ans+[len(a)]*(m+1-len(ans))
