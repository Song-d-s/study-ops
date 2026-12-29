class Solution:
    def countKConstraintSubstrings(self, s, k, queries):
        n = len(s)
        end = [n]*n
        prefix = [0]
        cnt = [0,0]
        l = 0
        for r,c in enumerate(s):
            cnt[int(c)] += 1
            while min(cnt)>k:
                end[l] = r
                cnt[int(s[l])] -= 1
                l += 1
            prefix.append(prefix[-1]+r-l+1)
        ans = []
        for l,r in queries:
            i = min(r+1,end[l])
            x = i-l
            ans.append(x*(x+1)//2+prefix[r+1]-prefix[i])
        return ans
