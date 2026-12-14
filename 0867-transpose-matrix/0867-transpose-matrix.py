class Solution:
    def transpose(self, matrix: list[list[int]]) -> list[list[int]]:
        n = len(matrix)
        m = len(matrix[0])
        ll = []
        for i in range(0,m):
            ll1 = []
            for j in range(0,n):
                ll1.append(matrix[j][i])
            ll.append(ll1)
        return ll
                
        