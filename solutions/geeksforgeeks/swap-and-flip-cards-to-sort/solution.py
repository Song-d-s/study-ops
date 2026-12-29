class Solution:
    def minOperations(self, front, back):
        from functools import lru_cache
        n = len(front)
        @lru_cache(None)
        def solve(mask,last):
            if not mask: return 0
            pos = n-mask.bit_count()
            best = 999
            rest = mask
            cost = 0
            while rest:
                bit = rest & -rest
                i = bit.bit_length()-1
                val = back[i] if (pos-i)%2 else front[i]
                if val>=last and cost<best:
                    best = min(best,cost+solve(mask^bit,val))
                rest ^= bit
                cost += 1
            return best
        ans = solve((1<<n)-1,0)
        return ans if ans<999 else -1
