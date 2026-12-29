class Solution:
    def findMaximumElegance(self, items, k):
        items.sort(reverse=True)
        seen = set()
        extra = []
        total = 0
        for p,c in items[:k]:
            total += p
            if c in seen:
                extra.append(p)
            seen.add(c)
        best = total+len(seen)**2
        for p,c in items[k:]:
            if not extra:
                break
            if c not in seen:
                seen.add(c)
                total += p-extra.pop()
                best = max(best,total+len(seen)**2)
        return best
