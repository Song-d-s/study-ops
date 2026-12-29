class Solution:
    def addSpaces(self, s, spaces):
        chunks = []
        start = 0
        for end in spaces:
            chunks.append(s[start:end])
            start = end
        chunks.append(s[start:])
        return ' '.join(chunks)
