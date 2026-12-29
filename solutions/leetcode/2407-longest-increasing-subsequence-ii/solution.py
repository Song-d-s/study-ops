class Solution:
    def lengthOfLIS(self, nums, k):
        n = 1<<max(nums).bit_length()
        tree = [0]*(2*n)
        for x in nums:
            l,r = n+max(0,x-k),n+x
            best = 0
            while l<r:
                if l&1:
                    best = max(best,tree[l])
                    l += 1
                if r&1:
                    r -= 1
                    best = max(best,tree[r])
                l //= 2
                r //= 2
            i = n+x
            while i and tree[i]<best+1:
                tree[i] = best+1
                i //= 2
        return tree[1]
