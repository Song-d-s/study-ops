class Solution:
    def findLatestTime(self, s):
        for t in range(719,-1,-1):
            candidate = f'{t//60:02d}:{t%60:02d}'
            if all(a=='?' or a==b for a,b in zip(s,candidate)):
                return candidate
