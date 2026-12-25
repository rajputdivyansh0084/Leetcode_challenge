
class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        if presses == 0:
            return 1

        ans = set()

        for mask in range(16):
            bits = bin(mask).count('1')

            if bits <= presses and (presses - bits) % 2 == 0:
                state = []

                for i in range(1, n + 1):
                    on = 1
                    on ^= (mask >> 0) & 1
                    on ^= (mask >> 1) & (i % 2 == 0)
                    on ^= (mask >> 2) & (i % 2 == 1)
                    on ^= (mask >> 3) & (i % 3 == 1)
                    state.append(on)

                ans.add(tuple(state))

        return len(ans)
