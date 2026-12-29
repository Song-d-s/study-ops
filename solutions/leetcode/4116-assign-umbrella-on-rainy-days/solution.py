class Solution:
    def assignUmbrella(self, rain: list[int]) -> list[str]:
        result = []
        alice = bob = 0
        for i, wet in enumerate(rain):
            if not wet:
                result.append("None")
            elif i + 1 < len(rain) and rain[i + 1] and alice <= bob:
                result.append("Alice")
                alice += 1
            else:
                result.append("Bob")
                bob += 1
        return result
