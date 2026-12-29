class Solution:
    def groupStrings(self, words):
        n = len(words)
        parent = list(range(n))
        size = [1]*n
        def root(i):
            while parent[i]!=i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i
        seen = {}
        for i,w in enumerate(words):
            mask = sum(1<<(ord(c)-97) for c in w)
            for key in [mask]+[mask^(1<<(ord(c)-97)) for c in w]:
                a,b = root(i),root(seen.setdefault(key,i))
                if a!=b:
                    parent[b] = a
                    size[a] += size[b]
        return [sum(i==p for i,p in enumerate(parent)),max(size)]
