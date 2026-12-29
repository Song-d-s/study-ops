class Solution:
    def processStr(self, s):
        result = []
        for c in s:
            if c=='*':
                if result:
                    result.pop()
            elif c=='#':
                result *= 2
            elif c=='%':
                result.reverse()
            else:
                result.append(c)
        return ''.join(result)
