class Solution:
    def countPairs(self, arr, k):
        arr.sort()
        l = ans = 0
        for i,x in enumerate(arr):
            while l<i and x-arr[l]>=k: l+=1
            ans += i-l
        return ans
