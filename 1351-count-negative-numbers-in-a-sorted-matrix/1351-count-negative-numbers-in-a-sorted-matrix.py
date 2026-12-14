class Solution:
    def countNegatives(self, grid: list[list[int]]) -> int:
        n = 0
        for i in grid:
            for j in i:
                if j < 0:
                    n += 1
        return n