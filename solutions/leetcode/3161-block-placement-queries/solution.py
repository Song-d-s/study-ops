class Solution:
    def getResults(self, queries):
        from sortedcontainers import SortedList
        n = max(q[1] for q in queries)+1
        s = SortedList([0,n]+[q[1] for q in queries if q[0]==1])
        tree = [0]*(n+1)
        def update(i,v):
            while i<=n:
                tree[i] = max(tree[i],v)
                i += i&-i
        for a,b in zip(s,s[1:]):
            update(b,b-a)
        ans = []
        for q in reversed(queries):
            x = q[1]
            j = s.bisect_right(x)-1
            if q[0]==1:
                update(s[j+1],s[j+1]-s[j-1])
                s.pop(j)
            else:
                v = x-s[j]
                while x:
                    v = max(v,tree[x])
                    x -= x&-x
                ans.append(v>=q[2])
        return ans[::-1]
