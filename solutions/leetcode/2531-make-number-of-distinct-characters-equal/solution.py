class Solution:
    def isItPossible(self, word1, word2):
        from collections import Counter
        a,b = Counter(word1),Counter(word2)
        for x in a:
            for y in b:
                if x==y:
                    if len(a)==len(b):
                        return True
                    continue
                left = len(a)-(a[x]==1)+(y not in a)
                right = len(b)-(b[y]==1)+(x not in b)
                if left==right:
                    return True
        return False
