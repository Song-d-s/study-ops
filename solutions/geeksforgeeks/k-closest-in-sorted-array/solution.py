class Solution:
    def findKClosest(self, arr, k, x):
        from bisect import bisect_left,bisect_right
        l,r = bisect_left(arr,x)-1,bisect_right(arr,x)
        ans = []
        for _ in range(k):
            if r==len(arr) or (l>=0 and x-arr[l]<arr[r]-x):
                ans.append(arr[l]); l-=1
            else:
                ans.append(arr[r]); r+=1
        return ans
