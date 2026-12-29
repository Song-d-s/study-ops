class Solution:
    def minAdjustmentCost(self, arr, target):
        from heapq import heappush, heappop
        left,right = [],[]
        cost = 0
        for i,v in enumerate(arr):
            x = min(v,100)
            cost += v-x
            d = i*target
            heappush(left,-x-d)
            heappush(right,x-d)
            if -left[0]-d > right[0]+d:
                a = -heappop(left)-d
                b = heappop(right)+d
                cost += a-b
                heappush(left,-b-d)
                heappush(right,a-d)
        return cost
