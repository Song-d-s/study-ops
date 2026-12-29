class Solution:
    def minimumPairRemoval(self, nums):
        from heapq import heapify,heappop,heappush
        n = len(nums)
        prev = [i-1 for i in range(n)]
        nxt = [i+1 for i in range(n)]
        q = [(nums[i]+nums[i+1],i,i+1) for i in range(n-1)]
        heapify(q)
        bad = sum(a>b for a,b in zip(nums,nums[1:]))
        ans = 0
        while bad:
            s,i,j = heappop(q)
            if nxt[i]!=j or nums[i]+nums[j]!=s:
                continue
            a,b = prev[i],nxt[j]
            bad -= nums[i]>nums[j]
            if a>=0:
                bad -= nums[a]>nums[i]
                bad += nums[a]>s
                heappush(q,(nums[a]+s,a,i))
            if b<n:
                bad -= nums[j]>nums[b]
                bad += s>nums[b]
                prev[b] = i
                heappush(q,(s+nums[b],i,b))
            nums[i] = s
            nxt[i],nxt[j] = b,-1
            ans += 1
        return ans
