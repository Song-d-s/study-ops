class Solution:
    def numberOfWays(self, corridor):
        seats = [i for i,c in enumerate(corridor) if c=='S']
        if not seats or len(seats)%2:
            return 0
        ans = 1
        for i in range(2,len(seats),2):
            ans = ans*(seats[i]-seats[i-1])%1000000007
        return ans
