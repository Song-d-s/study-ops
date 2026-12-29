class Solution:
    def mostBooked(self, n, meetings):
        from heapq import heappush,heappop
        counts = [0]*n
        free = list(range(n))
        busy = []
        for a,b in sorted(meetings):
            while busy and busy[0][0]<=a:
                heappush(free,heappop(busy)[1])
            if free:
                i = heappop(free)
            else:
                t,i = heappop(busy)
                b += t-a
            counts[i] += 1
            heappush(busy,(b,i))
        return counts.index(max(counts))
