class Solution:
    def countRotations(self, s: str, k: int) -> int:
        # A rotation cuts one edge of the circle. Removing a matching
        # edge lowers the score by one. Every other cut preserves it.
        equal = sum(ch == s[i - 1] for i, ch in enumerate(s))
        if k == equal:
            return len(s) - equal
        return equal if k == equal - 1 else 0
