class Solution:
    def kthSmallest(self, arr, k):
        arr.sort()
        l,r = 0,arr[-1]-arr[0]
        while l<r:
            m = (l+r)//2
            j = count = 0
            for i,x in enumerate(arr):
                while x-arr[j]>m: j+=1
                count += i-j
            if count>=k: r=m
            else: l=m+1
        return l
