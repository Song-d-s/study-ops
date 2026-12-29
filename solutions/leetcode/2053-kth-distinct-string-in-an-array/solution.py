class Solution:
    def kthDistinct(self, arr, k):
        from collections import Counter
        counts = Counter(arr)
        for word in arr:
            if counts[word] == 1:
                k -= 1
                if not k:
                    return word
        return ''
