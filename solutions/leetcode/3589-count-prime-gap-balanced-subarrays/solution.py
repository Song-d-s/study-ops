class Solution:
    def primeSubarray(self, nums, k):
        from collections import deque
        n = max(nums)
        prime = [False,False]+[True]*(n-1)
        for i in range(2,int(n**0.5)+1):
            if prime[i]:
                for j in range(i*i,n+1,i):
                    prime[j] = False
        low,high = deque(),deque()
        left = ans = 0
        prev = last = -1
        for i,x in enumerate(nums):
            if prime[x]:
                prev,last = last,i
                while low and nums[low[-1]]>x:
                    low.pop()
                while high and nums[high[-1]]<x:
                    high.pop()
                low.append(i)
                high.append(i)
                while nums[high[0]]-nums[low[0]]>k:
                    left = min(high[0],low[0])+1
                    if low[0]<left:
                        low.popleft()
                    if high[0]<left:
                        high.popleft()
            ans += max(0,prev-left+1)
        return ans
