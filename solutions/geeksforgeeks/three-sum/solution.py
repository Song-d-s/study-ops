class Solution:
    def triplets(self, arr):
        arr.sort()
        ans = []
        for i,x in enumerate(arr):
            if i and x==arr[i-1]:
                continue
            l,r = i+1,len(arr)-1
            while l<r:
                s = x+arr[l]+arr[r]
                if s>0:
                    r -= 1
                elif s<0:
                    l += 1
                else:
                    ans.append([x,arr[l],arr[r]])
                    l += 1
                    while l<r and arr[l]==arr[l-1]:
                        l += 1
        return ans
