class Solution:
    def partitionString(self, s):
        seen = set()
        result = []
        start = 0
        for i in range(1,len(s)+1):
            word = s[start:i]
            if word not in seen:
                seen.add(word)
                result.append(word)
                start = i
        return result
