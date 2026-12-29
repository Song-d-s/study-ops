class Solution:
    def countBeautifulPairs(self, nums):
        from math import gcd
        freq = [0]*10
        count = 0
        for x in nums:
            count += sum(freq[d] for d in range(1,10) if gcd(d,x%10)==1)
            freq[int(str(x)[0])] += 1
        return count
