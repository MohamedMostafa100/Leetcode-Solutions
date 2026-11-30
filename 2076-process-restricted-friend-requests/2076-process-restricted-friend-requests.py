class DSU:
    def __init__(self, n: int):
        self.parent = [i for i in range(n)]
        self.rank = [0 for _ in range(n)]

    def find(self, x: int) -> int:
        while x != self.parent[x]:
            x = self.parent[x]
        return x
    
    def unite(self, x: int, y: int) -> None:
        parX = self.find(x)
        parY = self.find(y)
        if parX == parY:
            return
        if self.rank[parX] > self.rank[parY]:
            self.parent[parY] = parX
        elif self.rank[parX] < self.rank[parY]:
            self.parent[parX] = parY
        else:
            self.parent[parY] = parX
            self.rank[parX] += 1
class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        res = []
        dsu = DSU(n)
        for u, v in requests:
            u = dsu.find(u)
            v = dsu.find(v)
            valid = True
            for x, y in restrictions:
                x = dsu.find(x)
                y = dsu.find(y)
                if (u == x and v == y) or (u == y and v == x):
                    res.append(False)
                    valid = False
                    break
            if valid:
                res.append(True)
                dsu.unite(u, v)
        return res

        