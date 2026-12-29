class Solution:
    def longestRepeating(self, s, queryCharacters, queryIndices):
        from sortedcontainers import SortedList
        a = list(s)
        n = len(a)
        cuts = SortedList([0,n])
        lengths = SortedList([n])
        def update(i):
            if i<=0 or i>=n:
                return
            j = cuts.bisect_left(i)
            if a[i]!=a[i-1] and cuts[j]!=i:
                l,r = cuts[j-1],cuts[j]
                lengths.remove(r-l)
                lengths.add(i-l)
                lengths.add(r-i)
                cuts.add(i)
            elif a[i]==a[i-1] and cuts[j]==i:
                l,r = cuts[j-1],cuts[j+1]
                lengths.remove(i-l)
                lengths.remove(r-i)
                lengths.add(r-l)
                cuts.remove(i)
        for i in range(1,n):
            update(i)
        ans = []
        for i,c in zip(queryIndices,queryCharacters):
            a[i] = c
            update(i)
            update(i+1)
            ans.append(lengths[-1])
        return ans
