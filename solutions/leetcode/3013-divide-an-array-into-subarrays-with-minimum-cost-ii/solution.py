class Solution:
    def minimumCost(self, nums, k, dist):
        from sortedcontainers import SortedList
        a = SortedList(nums[1:dist+2])
        total = best = sum(a[:k-1])
        for i in range(dist+2,len(nums)):
            old = nums[i-dist-1]
            total += min(0,nums[i]-a[k-2])
            a.add(nums[i])
            total += max(0,a[k-1]-old)
            a.remove(old)
            best = min(best,total)
        return best+nums[0]
