class Solution:
    def countPalindromes(self, s):
        a = list(map(int,s))
        left,right = [0]*10,[0]*10
        l,r = [0]*100,[0]*100
        for x in reversed(a):
            for y in range(10):
                r[10*y+x] += right[y]
            right[x] += 1
        ans = 0
        for x in a:
            right[x] -= 1
            for y in range(10):
                r[10*y+x] -= right[y]
            ans += sum(u*v for u,v in zip(l,r))
            for y in range(10):
                l[10*y+x] += left[y]
            left[x] += 1
        return ans%1000000007
