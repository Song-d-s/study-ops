class Solution:
    def compressedString(self, word):
        from itertools import groupby
        ans = []
        for c,g in groupby(word):
            q,r = divmod(sum(1 for _ in g),9)
            ans.append(('9'+c)*q)
            if r:
                ans.append(str(r)+c)
        return ''.join(ans)
