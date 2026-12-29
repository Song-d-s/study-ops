class Solution:
    def modifyString(self, s):
        chars = list(s)
        for i, ch in enumerate(chars):
            if ch == '?':
                prev = chars[i-1] if i else ''
                following = chars[i+1] if i+1 < len(s) else ''
                chars[i] = next(c for c in 'abc' if c not in (prev,following))
        return ''.join(chars)
