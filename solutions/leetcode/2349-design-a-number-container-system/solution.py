class NumberContainers:
    def __init__(self):
        self.values = {}
        self.indices = {}

    def change(self, index, number):
        import heapq
        self.values[index] = number
        heapq.heappush(self.indices.setdefault(number,[]),index)

    def find(self, number):
        import heapq
        heap = self.indices.get(number,[])
        while heap and self.values[heap[0]]!=number:
            heapq.heappop(heap)
        return heap[0] if heap else -1
