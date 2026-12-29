class Solution:
    def longestSubstring(self, s):
        def find(k):
            first={}
            best=len(s)
            for i in range(len(s)-k+1):
                j=first.setdefault(s[i:i+k],i)
                if i-j>=k: best=min(best,j)
            return best
        lo,hi=0,len(s)//2
        while lo<hi:
            mid=(lo+hi+1)//2
            if find(mid)<len(s): lo=mid
            else: hi=mid-1
        if not lo: return "-1"
        j=find(lo)
        return s[j:j+lo]
