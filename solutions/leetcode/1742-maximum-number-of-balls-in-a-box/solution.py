class Solution:
    def countBalls(self, lowLimit, highLimit):
        from collections import Counter
        boxes = Counter(sum(map(int,str(x))) for x in range(lowLimit, highLimit+1))
        return max(boxes.values())
