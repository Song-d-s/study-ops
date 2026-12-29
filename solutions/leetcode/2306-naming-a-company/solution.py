class Solution:
    def distinctNames(self, ideas):
        groups = [set() for _ in range(26)]
        for word in ideas:
            groups[ord(word[0])-97].add(word[1:])
        ans = 0
        for i,a in enumerate(groups):
            for b in groups[:i]:
                shared = len(a&b)
                ans += 2*(len(a)-shared)*(len(b)-shared)
        return ans
