class Solution:
    def numberOfBeams(self, bank):
        prev = total = 0
        for row in bank:
            count = row.count('1')
            if count:
                total += count*prev
                prev = count
        return total
