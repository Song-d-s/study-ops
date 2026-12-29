class Solution:
    def canTraverseAllPairs(self, nums):
        if len(nums)==1:
            return True
        if 1 in nums:
            return False
        nums = list(set(nums))
        m = max(nums)
        spf = list(range(m+1))
        for i in range(2,int(m**0.5)+1):
            if spf[i]==i:
                for j in range(i*i,m+1,i):
                    spf[j] = i
        parent = list(range(m+1))
        def root(x):
            while parent[x]!=x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        for x in nums:
            y = x
            while y>1:
                p = spf[y]
                parent[root(p)] = root(x)
                y //= p
        return len({root(x) for x in nums})==1
