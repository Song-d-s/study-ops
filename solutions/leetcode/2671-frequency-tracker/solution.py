class FrequencyTracker:
    def __init__(self):
        from collections import Counter
        self.freq = Counter()
        self.counts = Counter()

    def add(self, number):
        prev = self.freq[number]
        if prev:
            self.counts[prev] -= 1
        self.freq[number] += 1
        self.counts[prev+1] += 1

    def deleteOne(self, number):
        prev = self.freq[number]
        if prev:
            self.counts[prev] -= 1
            self.freq[number] -= 1
            if prev>1:
                self.counts[prev-1] += 1

    def hasFrequency(self, frequency):
        return self.counts[frequency]>0
