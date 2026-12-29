class Solution:
    def splitString(self,s):
        def check(i,prev):
            if i==len(s): return True
            if prev==0: return False
            v=0
            for j in range(i,len(s)):
                v=10*v+int(s[j])
                if v>=prev: break
                if v==prev-1 and check(j+1,v): return True
            return False
        return any(check(i,int(s[:i])) for i in range(1,len(s)))
