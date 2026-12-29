class Solution:
    def countPermutations(self, complexity):
        if min(complexity[1:])<=complexity[0]:
            return 0
        ans = 1
        for i in range(2,len(complexity)):
            ans = ans*i%1000000007
        return ans
