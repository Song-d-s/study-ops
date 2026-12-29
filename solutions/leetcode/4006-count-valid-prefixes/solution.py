class Solution:
    def countValidPrefixes(self, s: str) -> int:
        balance = count = 0
        for bit in s:
            balance += 1 if bit == "1" else -1
            count += abs(balance) <= 1
        return count
