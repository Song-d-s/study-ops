class Solution:
    def pyramidTransition(self,bottom,allowed):
        from collections import defaultdict
        from functools import cache
        from itertools import product
        choices=defaultdict(list)
        for a,b,c in allowed: choices[a+b].append(c)
        @cache
        def build(row):
            if len(row)==1: return True
            opts=[choices[row[i:i+2]] for i in range(len(row)-1)]
            return any(build(''.join(r)) for r in product(*opts))
        return build(bottom)
