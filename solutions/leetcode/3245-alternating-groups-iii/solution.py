class Solution:
    def numberOfAlternatingGroups(self, colors, queries):
        from sortedcontainers import SortedList
        n = len(colors)
        cuts = SortedList()
        cnt = [0]*(n+1)
        sizes = [0]*(n+1)
        def change(a,b,v):
            length = (b-a)%n or n
            i = length
            while i:
                cnt[i] += v
                sizes[i] += length*v
                i -= i&-i
        def toggle(i):
            if i in cuts:
                cuts.remove(i)
                v = -1
            else:
                v = 1
            if cuts:
                j = cuts.bisect_left(i)
                a,b = cuts[j-1],cuts[j%len(cuts)]
                change(a,b,-v)
                change(a,i,v)
                change(i,b,v)
            else:
                change(i,i,v)
            if v==1:
                cuts.add(i)
        for i in range(n):
            if colors[i]==colors[i-1]:
                toggle(i)
        ans = []
        for q in queries:
            if q[0]==1:
                i = q[1]
                total = 0
                while i<=n:
                    total += sizes[i]-(q[1]-1)*cnt[i]
                    i += i&-i
                ans.append(total if cuts else n)
            elif colors[q[1]]!=q[2]:
                colors[q[1]] = q[2]
                toggle(q[1])
                toggle((q[1]+1)%n)
        return ans
