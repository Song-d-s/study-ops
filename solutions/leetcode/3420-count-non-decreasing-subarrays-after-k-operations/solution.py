class Solution:
    def countNonDecreasingSubarrays(self, nums, k):
        from collections import deque
        q = deque()
        right = len(nums)-1
        cost = ans = 0
        for i in range(right,-1,-1):
            x = nums[i]
            while q and nums[q[-1]]<x:
                j = q.pop()
                length = (q[-1] if q else right+1)-j
                cost += length*(x-nums[j])
            q.append(i)
            while cost>k:
                cost -= nums[q[0]]-nums[right]
                if q[0]==right:
                    q.popleft()
                right -= 1
            ans += right-i+1
        return ans
