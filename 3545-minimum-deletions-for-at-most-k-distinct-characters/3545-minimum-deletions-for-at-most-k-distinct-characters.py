
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = sorted(Counter(s).values())
        ans = 0

        while len(freq) > k:
            ans += freq.pop(0)

        return ans