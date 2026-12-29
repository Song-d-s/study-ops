class Solution:
    def minInsAndDel(self, a, b):
        from bisect import bisect_left
        ok = set(b)
        tails = []
        for x in a:
            if x in ok:
                i = bisect_left(tails,x)
                if i==len(tails): tails.append(x)
                else: tails[i]=x
        return len(a)+len(b)-2*len(tails)
