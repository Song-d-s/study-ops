class Solution:
    def maxProduct(self, nums, k, limit):
        if abs(k)>sum(nums):
            return -1
        shift = sum(nums)
        dp = {}
        for x in nums:
            nxt = dp.copy()
            key = min(limit+1,x),1
            nxt[key] = nxt.get(key,0)|(1<<(shift+x))
            for (p,odd),bits in dp.items():
                key = min(limit+1,p*x),1-odd
                nxt[key] = nxt.get(key,0)|(bits>>x if odd else bits<<x)
            dp = nxt
        best = -1
        for (p,_),bits in dp.items():
            if p<=limit and bits>>(shift+k)&1:
                best = max(best,p)
        return best
