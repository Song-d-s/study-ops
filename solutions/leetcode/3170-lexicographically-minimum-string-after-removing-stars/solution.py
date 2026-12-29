class Solution:
    def clearStars(self, s):
        import heapq
        heap = []
        chars = list(s)
        for i,c in enumerate(s):
            if c=='*':
                _,j = heapq.heappop(heap)
                chars[-j] = chars[i] = ''
            else:
                heapq.heappush(heap,(c,-i))
        return ''.join(chars)
