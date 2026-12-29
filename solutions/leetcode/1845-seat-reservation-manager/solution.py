class SeatManager:
    def __init__(self,n):
        self.a=list(range(1,n+1))
    def reserve(self):
        from heapq import heappop
        return heappop(self.a)
    def unreserve(self,seatNumber):
        from heapq import heappush
        heappush(self.a,seatNumber)
