class Solution:
    def maximumTime(self, time):
        h, i, _, m, s = time
        if h == '?':
            h = '2' if i == '?' or i <= '3' else '1'
        if i == '?':
            i = '3' if h == '2' else '9'
        return h+i+':'+('5' if m == '?' else m)+('9' if s == '?' else s)
