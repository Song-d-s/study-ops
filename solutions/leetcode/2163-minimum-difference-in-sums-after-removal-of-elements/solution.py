class Solution:
    def minimumDifference(self, nums):
        from heapq import heapify,heapreplace
        n = len(nums)//3
        h = [-v for v in nums[:n]]
        heapify(h)
        total = -sum(h)
        left = [total]
        for v in nums[n:2*n]:
            if v < -h[0]:
                total += v+heapreplace(h,-v)
            left.append(total)
        h = nums[2*n:]
        heapify(h)
        total = sum(h)
        ans = left[n]-total
        for i in reversed(range(n)):
            v = nums[n+i]
            if v>h[0]:
                total += v-heapreplace(h,v)
            ans = min(ans,left[i]-total)
        return ans
