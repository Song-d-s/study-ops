class Solution:
    def shortestToChar(self, s, c):
        n = len(s)
        result = [n] * n
        prev = -n
        for i, ch in enumerate(s):
            if ch == c:
                prev = i
            result[i] = i - prev
        prev = 2 * n
        for i in range(n-1, -1, -1):
            if s[i] == c:
                prev = i
            result[i] = min(result[i], prev - i)
        return result
