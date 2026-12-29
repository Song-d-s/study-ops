class Solution:
    def canMakePalindromeQueries(self, s, queries):
        n = len(s)//2
        a,b = s[:n],s[n:][::-1]
        def prefix(t):
            p = [[0]*26]
            for c in t:
                row = p[-1].copy()
                row[ord(c)-97] += 1
                p.append(row)
            return p
        x,y = prefix(a),prefix(b)
        diff = [0]
        for u,v in zip(a,b):
            diff.append(diff[-1]+(u!=v))
        def check(l,r,c,d):
            r += 1
            c,d = 2*n-1-d,2*n-c
            i,j = max(l,c),min(r,d)
            j = max(i,j)
            covered = diff[r]-diff[l]+diff[d]-diff[c]-diff[j]+diff[i]
            if covered!=diff[n]:
                return False
            for k in range(26):
                u = x[r][k]-x[l][k]-y[r][k]+y[l][k]+y[j][k]-y[i][k]
                v = y[d][k]-y[c][k]-x[d][k]+x[c][k]+x[j][k]-x[i][k]
                if u<0 or u!=v:
                    return False
            return True
        return [check(*q) for q in queries]
