class Solution:
    def shortestMatchingSubstring(self, s, p):
        from bisect import bisect_left
        def matches(w):
            if not w:
                return range(len(s)+1)
            t = w+'#'+s
            pi = [0]*len(t)
            ans = []
            j = 0
            for i in range(1,len(t)):
                while j and t[i]!=t[j]:
                    j = pi[j-1]
                j += t[i]==t[j]
                pi[i] = j
                if j==len(w):
                    ans.append(i-2*j)
            return ans
        a,b,c = p.split('*')
        x,y,z = map(matches,(a,b,c))
        ans = len(s)+1
        for i in x:
            j = bisect_left(y,i+len(a))
            if j==len(y):
                break
            k = bisect_left(z,y[j]+len(b))
            if k==len(z):
                break
            ans = min(ans,z[k]+len(c)-i)
        return ans if ans<=len(s) else -1
