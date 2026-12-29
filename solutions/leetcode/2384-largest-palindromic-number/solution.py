class Solution:
    def largestPalindromic(self, num):
        from collections import Counter
        freq = Counter(num)
        digits = sorted(freq,reverse=True)
        left = ''.join(x*(freq[x]//2) for x in digits).lstrip('0')
        mid = next((x for x in digits if freq[x]%2),'')
        return left+mid+left[::-1] or '0'
