class Solution:
    def medianOfUniquenessArray(self, nums):
        n = len(nums)
        goal = (n*(n+1)//2+1)//2
        def ok(k):
            count = {}
            i = total = 0
            for j,x in enumerate(nums):
                count[x] = count.get(x,0)+1
                while len(count)>k:
                    y = nums[i]
                    count[y] -= 1
                    if count[y]==0:
                        del count[y]
                    i += 1
                total += j-i+1
                if total>=goal:
                    return True
            return False
        l,r = 1,len(set(nums))
        while l<r:
            mid = (l+r)//2
            if ok(mid):
                r = mid
            else:
                l = mid+1
        return l
