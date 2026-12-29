class Solution:
    def getLucky(self, s, k):
        value = ''.join(str(ord(c)-96) for c in s)
        for _ in range(k):
            value = str(sum(map(int,value)))
        return int(value)
