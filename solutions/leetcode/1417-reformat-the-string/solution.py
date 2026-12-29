class Solution:
    def reformat(self, s):
        a = [ch for ch in s if ch.isdigit()]
        b = [ch for ch in s if ch.isalpha()]
        if abs(len(a)-len(b)) > 1:
            return ''
        if len(b) > len(a):
            a, b = b, a
        result = list(s)
        result[::2], result[1::2] = a, b
        return ''.join(result)
