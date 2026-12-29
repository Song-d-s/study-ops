class Solution:
    def findEvenNumbers(self, digits):
        from collections import Counter
        counts = Counter(digits)
        return [i for i in range(100,1000,2) if not (Counter(map(int,str(i))) - counts)]
