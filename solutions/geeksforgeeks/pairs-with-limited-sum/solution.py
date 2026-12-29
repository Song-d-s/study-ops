class Solution:
    def countPairs(self, arr, target):
        arr.sort()
        i,j = 0,len(arr)-1
        ans = 0
        while i<j:
            if arr[i]+arr[j]<target:
                ans += j-i
                i += 1
            else:
                j -= 1
        return ans
