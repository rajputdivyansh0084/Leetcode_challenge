class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        m = len(t)

        left = [-1] * (n + 1)
        right = [-1] * (n + 1)

        j = 0
        for i in range(n):
            while j < m and s[i] != t[j]:
                j += 1

            if j < m:
                left[i + 1] = j
                j += 1
            else:
                left[i + 1] = m

        j = m - 1
        right[n] = m

        for i in range(n - 1, -1, -1):
            while j >= 0 and s[i] != t[j]:
                j -= 1

            if j >= 0:
                right[i] = j
                j -= 1

        for i in range(n):
            if left[i] != m and right[i + 1] != -1:
                if right[i + 1] - left[i] >= 2:
                    return True

        return False