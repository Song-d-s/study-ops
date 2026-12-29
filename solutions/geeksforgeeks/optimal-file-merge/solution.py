class Solution:
    def minComputation(self, files):
        from heapq import heapify,heappop,heappush
        heapify(files)
        ans=0
        while len(files)>1:
            cost=heappop(files)+heappop(files)
            ans+=cost
            heappush(files,cost)
        return ans
