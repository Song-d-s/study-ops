class Solution:
    def minOperations(self, nums, x, k):
        from sortedcontainers import SortedList
        n = len(nums)
        low,high = SortedList(),SortedList()
        a = b = 0
        costs = [0]*(n+1)
        for i,v in enumerate(nums,1):
            if not low or v<=low[-1]:
                low.add(v)
                a += v
            else:
                high.add(v)
                b += v
            if i>x:
                u = nums[i-x-1]
                if u in low:
                    low.remove(u)
                    a -= u
                else:
                    high.remove(u)
                    b -= u
            while len(low)>len(high)+1:
                u = low.pop()
                a -= u
                high.add(u)
                b += u
            while len(low)<len(high):
                u = high.pop(0)
                b -= u
                low.add(u)
                a += u
            costs[i] = b-a+low[-1]*(len(low)-len(high))
        dp = [0]*(n+1)
        for j in range(1,k+1):
            nxt = [float('inf')]*(n+1)
            for i in range(x*j,n+1):
                nxt[i] = min(nxt[i-1],dp[i-x]+costs[i])
            dp = nxt
        return dp[n]
