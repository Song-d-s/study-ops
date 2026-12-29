class Solution:
    def minimumMoves(self, grid):
        from functools import cache
        extra,empty = [],[]
        for i,row in enumerate(grid):
            for j,x in enumerate(row):
                if not x:
                    empty.append((i,j))
                else:
                    extra.extend([(i,j)]*(x-1))
        @cache
        def solve(mask):
            if not mask:
                return 0
            a,b = empty[mask.bit_count()-1]
            return min(abs(a-x)+abs(b-y)+solve(mask^(1<<i)) for i,(x,y) in enumerate(extra) if mask>>i&1)
        return solve((1<<len(extra))-1)
