class Solution:
    def countIncreasing(self, arr):
        run = ans = 0
        for i in range(1,len(arr)):
            run = run+1 if arr[i]>arr[i-1] else 0
            ans += run
        return ans
