class Solution:
    def findCrossingTime(self, n, k, time):
        from heapq import heappop,heappush,heapify
        def priority(i):
            return (-time[i][0]-time[i][2],-i)
        left = [priority(i) for i in range(k)]
        heapify(left)
        right,picking,putting = [],[],[]
        t = 0
        while n or right or picking:
            for busy,ready in ((picking,right),(putting,left)):
                while busy and busy[0][0]<=t:
                    heappush(ready,priority(heappop(busy)[1]))
            if right:
                i = -heappop(right)[1]
                t += time[i][2]
                heappush(putting,(t+time[i][3],i))
            elif n and left:
                i = -heappop(left)[1]
                n -= 1
                t += time[i][0]
                heappush(picking,(t+time[i][1],i))
            else:
                t = min(q[0][0] for q in (picking,putting) if q)
        return t
