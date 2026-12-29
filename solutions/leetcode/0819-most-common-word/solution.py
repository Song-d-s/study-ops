class Solution:
    def mostCommonWord(self, paragraph, banned):
        import re
        from collections import Counter
        blocked = set(banned)
        words = re.findall('[a-z]+', paragraph.lower())
        return Counter(w for w in words if w not in blocked).most_common(1)[0][0]
