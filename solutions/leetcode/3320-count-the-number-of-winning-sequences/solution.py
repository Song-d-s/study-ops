class Solution:
    def countWinningSequences(self, s):
        m = 1000000007
        a = [1]
        b = [1]
        c = [1]
        for x in s:
            u = [(y+z)%m for y,z in zip(b,c)]
            v = [(y+z)%m for y,z in zip(a,c)]
            w = [(y+z)%m for y,z in zip(a,b)]
            i = 'FWE'.index(x)
            rows = [u,v,w]
            rows[i] = [0]+rows[i]+[0]
            rows[(i+1)%3] = [0,0]+rows[(i+1)%3]
            rows[(i+2)%3] += [0,0]
            a,b,c = rows
        ans = sum(sum(row[len(s)+1:]) for row in (a,b,c))
        return ans*pow(2,-1,m)%m
