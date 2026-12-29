class Solution:
    def countSubstring(self, s):
        from collections import defaultdict
        f = defaultdict(int)
        f[0] = 1
        ans = less = v = 0
        for c in s:
            if c=='1':
                less += f[v]
                v += 1
            else:
                v -= 1
                less -= f[v]
            ans += less
            f[v] += 1
        return ans
