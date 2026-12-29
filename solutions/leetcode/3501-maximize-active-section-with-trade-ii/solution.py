class Solution:
    def maxActiveSectionsAfterTrade(self, s, queries):
        from bisect import bisect_left,bisect_right
        starts,ends = [],[]
        for i,c in enumerate(s):
            if c=='0':
                if i==0 or s[i-1]=='1':
                    starts.append(i)
                if i==len(s)-1 or s[i+1]=='1':
                    ends.append(i)
        n = len(starts)
        base = s.count('1')
        size = [b-a+1 for a,b in zip(starts,ends)]
        tree = [0]*(2*n+2)
        for i in range(n-1):
            tree[n+i] = size[i]+size[i+1]
        for i in range(n-1,0,-1):
            tree[i] = max(tree[i*2],tree[i*2+1])
        ans = []
        for l,r in queries:
            a,b = bisect_left(ends,l),bisect_right(starts,r)-1
            if a>=b:
                ans.append(base)
                continue
            left = ends[a]-max(l,starts[a])+1
            right = min(r,ends[b])-starts[b]+1
            if b==a+1:
                ans.append(base+left+right)
                continue
            best = max(left+size[a+1],right+size[b-1])
            i,j = a+1+n,b-1+n
            while i<j:
                if i&1:
                    best = max(best,tree[i])
                    i += 1
                if j&1:
                    j -= 1
                    best = max(best,tree[j])
                i //= 2
                j //= 2
            ans.append(base+best)
        return ans
