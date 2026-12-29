class Solution:
    def robotWithString(self, s):
        from collections import Counter
        freq = Counter(s)
        letters = sorted(freq,reverse=True)
        stack = []
        ans = []
        for c in s:
            stack.append(c)
            freq[c] -= 1
            while letters and not freq[letters[-1]]:
                letters.pop()
            while stack and (not letters or stack[-1]<=letters[-1]):
                ans.append(stack.pop())
        return ''.join(ans)
