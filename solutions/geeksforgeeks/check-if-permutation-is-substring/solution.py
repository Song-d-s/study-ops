class Solution:
    def search(self, txt, pat):
        from collections import Counter
        need=Counter(pat)
        missing=m=len(pat)
        for i,c in enumerate(txt):
            if need[c]>0: missing-=1
            need[c]-=1
            if i>=m:
                old=txt[i-m]
                need[old]+=1
                if need[old]>0: missing+=1
            if not missing: return True
        return False
