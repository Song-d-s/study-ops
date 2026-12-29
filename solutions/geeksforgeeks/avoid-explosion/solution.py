class Solution:
    def avoidExp(self, mix, danger):
        p = list(range(1001))
        bad = [set() for _ in p]
        for x,y in danger:
            bad[x].add(y); bad[y].add(x)
        ans = []
        for a,b in mix:
            x,y = p[a],p[b]
            if y in bad[x]:
                ans.append("false")
                continue
            ans.append("true")
            if x==y: continue
            for z in bad[y]:
                bad[z].discard(y); bad[z].add(x)
            bad[x].update(bad[y])
            p = [x if i==y else i for i in p]
        return ans
