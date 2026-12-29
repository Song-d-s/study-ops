class Solution:
    def smallestString(self, s):
        chars = list(s)
        i = 0
        while i<len(s) and s[i]=='a':
            i += 1
        if i==len(s):
            return s[:-1]+'z'
        while i<len(s) and s[i]!='a':
            chars[i] = chr(ord(s[i])-1)
            i += 1
        return ''.join(chars)
