class Solution:
    def minimumRefill(self, plants, capacityA, capacityB):
        a,b = capacityA,capacityB
        i,j = 0,len(plants)-1
        count = 0
        while i<j:
            if a<plants[i]:
                a = capacityA
                count += 1
            if b<plants[j]:
                b = capacityB
                count += 1
            a -= plants[i]
            b -= plants[j]
            i += 1
            j -= 1
        return count + (i==j and max(a,b)<plants[i])
