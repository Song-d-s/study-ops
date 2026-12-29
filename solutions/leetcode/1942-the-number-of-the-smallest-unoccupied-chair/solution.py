class Solution:
    def smallestChair(self, times, targetFriend):
        import heapq
        free = list(range(len(times)))
        busy = []
        for i in sorted(range(len(times)), key=lambda i: times[i][0]):
            start, end = times[i]
            while busy and busy[0][0] <= start:
                heapq.heappush(free, heapq.heappop(busy)[1])
            chair = heapq.heappop(free)
            if i == targetFriend:
                return chair
            heapq.heappush(busy, (end, chair))
