class Solution:
    def maxCompatibilitySum(self, students, mentors):
        scores = [[sum(a==b for a,b in zip(s,m)) for m in mentors] for s in students]
        dp = {0:0}
        for row in scores:
            nxt = {}
            for mask,total in dp.items():
                for j,v in enumerate(row):
                    bit = 1 << j
                    if not mask & bit:
                        nxt[mask|bit] = max(nxt.get(mask|bit,0),total+v)
            dp = nxt
        return max(dp.values())
