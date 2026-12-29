class Solution:
    def expressiveWords(self,s,words):
        from itertools import groupby
        def groups(w):
            return [(c,len(list(g))) for c,g in groupby(w)]
        target=groups(s)
        def valid(g):
            if len(g)!=len(target): return False
            for (a,x),(b,y) in zip(target,g):
                if a!=b or x<y or (x!=y and x<3): return False
            return True
        return sum(valid(groups(w)) for w in words)
