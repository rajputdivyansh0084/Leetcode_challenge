class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        n = len(s)
        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        for a, b in pairs:
            pa = find(a)
            pb = find(b)

            if pa != pb:
                parent[pa] = pb

        groups = {}

        for i in range(n):
            root = find(i)
            if root not in groups:
                groups[root] = []
            groups[root].append(s[i])

        for group in groups.values():
            group.sort(reverse=True)

        ans = []

        for i in range(n):
            root = find(i)
            ans.append(groups[root].pop())

        return "".join(ans)