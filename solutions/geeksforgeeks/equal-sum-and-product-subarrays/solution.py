class Solution:
    def countSubarrays(self, arr):
        limit = sum(arr)
        ans = 0
        for i in range(len(arr)):
            s,p = 0,1
            for x in arr[i:]:
                s += x
                p *= x
                if p>limit: break
                ans += s==p
        return ans
