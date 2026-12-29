class Solution:
    def countBeautifulStrings(self, queries):
        mod = 1000000007
        if not hasattr(Solution,'counts'):
            ans = [0]*1001
            zero = [0]*1001
            rows = [zero]*5 + [[26*pow(25,-1,mod)%mod]*1001]
            for c in range(1,1000):
                a,b,d,e = rows[-2],rows[-3],rows[-4],rows[-5]
                pref = [0]*1001
                for n in range(1,1001):
                    val = a[n-1]
                    if n>=10: val += b[n-10]-a[n-10]
                    if n>=100: val += d[n-100]-b[n-100]
                    if n>=1000: val += e[0]-d[0]
                    val = val*25%mod
                    pref[n] = (pref[n-1]+val)%mod
                    if n>c: ans[n] += val
                rows = rows[1:]+[pref]
            Solution.counts = [x%mod for x in ans]
        return [Solution.counts[x] for x in queries]
