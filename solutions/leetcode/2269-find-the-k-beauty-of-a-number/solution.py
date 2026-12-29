class Solution:
    def divisorSubstrings(self, num, k):
        s = str(num)
        count = 0
        for i in range(len(s)-k+1):
            d = int(s[i:i+k])
            if d and num % d == 0:
                count += 1
        return count
