class Solution:
    def threeSum(self, arr, target):
        arr.sort()
        ans = []
        for i,x in enumerate(arr):
            if i and x == arr[i-1]:
                continue
            l,r = i+1,len(arr)-1
            while l<r:
                s = x+arr[l]+arr[r]
                if s == target:
                    ans.append([x,arr[l],arr[r]])
                    l += 1
                    while l<r and arr[l]==arr[l-1]:
                        l += 1
                elif s < target:
                    l += 1
                else:
                    r -= 1
        return ans
