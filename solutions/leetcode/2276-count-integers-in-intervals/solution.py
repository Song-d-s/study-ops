class CountIntervals:
    def __init__(self):
        from sortedcontainers import SortedList
        self.ranges = SortedList()
        self.size = 0

    def add(self, left, right):
        a = self.ranges
        i = a.bisect_left((left,))
        if i and a[i-1][1]>=left-1:
            i -= 1
        while i<len(a) and a[i][0]<=right+1:
            x,y = a.pop(i)
            self.size -= y-x+1
            left = min(left,x)
            right = max(right,y)
        self.size += right-left+1
        a.add((left,right))

    def count(self):
        return self.size
