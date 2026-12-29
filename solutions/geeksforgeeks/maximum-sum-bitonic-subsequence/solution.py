class Solution:
    def maxSumBS(self, arr):
        rank = {x:i for i,x in enumerate(sorted(set(arr)),1)}
        def scores(seq):
            tree = [0]*(len(rank)+1)
            ans = []
            for x in seq:
                i = rank[x]-1
                v = 0
                while i:
                    v = max(v,tree[i])
                    i -= i & -i
                ans.append(v+x)
                i = rank[x]
                while i<len(tree):
                    tree[i] = max(tree[i],v+x)
                    i += i & -i
            return ans
        return max(a+b-x for a,b,x in zip(scores(arr),scores(arr[::-1])[::-1],arr))
