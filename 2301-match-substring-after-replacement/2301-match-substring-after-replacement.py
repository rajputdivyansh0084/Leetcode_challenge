class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        mp = {}

        for a, b in mappings:
            if a not in mp:
                mp[a] = set()
            mp[a].add(b)

        m = len(sub)

        for i in range(len(s) - m + 1):
            found = True

            for j in range(m):
                if s[i + j] != sub[j] and s[i + j] not in mp.get(sub[j], set()):
                    found = False
                    break

            if found:
                return True

        return False