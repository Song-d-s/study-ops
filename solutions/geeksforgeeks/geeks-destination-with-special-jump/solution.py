class Solution:
    def minTime(self, a, b, d, l, r):
        def prefix(n):
            q,rem=divmod(max(0,n-a),a-b)
            extra=(a-b)*q*(q+1)//2+rem*(q+1)
            return n*(n+1)//2+n+2*b*extra
        return (prefix(d-l)-prefix(d-r-1))%1000000007
