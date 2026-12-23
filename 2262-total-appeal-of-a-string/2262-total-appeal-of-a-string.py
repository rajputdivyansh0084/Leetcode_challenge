
class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26
        total = 0
        ans = 0

        for i, ch in enumerate(s):
            x = ord(ch) - ord('a')
            total += i - last[x]
            ans += total
            last[x] = i

        return ans
