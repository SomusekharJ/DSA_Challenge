class Solution:
    def matrixBlockSum(self, mat: list[list[int]], k: int) -> list[list[int]]:
        rows = len(mat)
        columns = len(mat[0])
        prefix = [[0] * (columns + 1) for i in range(rows + 1)]
        for i in range(1,rows+1):
            for j in range(1,columns+1):
                prefix[i][j] = (mat[i-1][j-1] 
                + prefix[i-1][j]
                + prefix[i][j-1]
                - prefix[i-1][j-1]
                )
        result = [[0] * columns for i in range(rows)]
        for i in range(rows):
            for j in range(columns):
                r1 = max(0,i-k)
                r2 = min(rows-1,i+k)
                c1 = max(0,j-k)
                c2 = min(columns-1,j+k)
                result[i][j] = (prefix[r2+1][c2+1] 
                - prefix[r1][c2+1]
                - prefix[r2+1][c1]
                + prefix[r1][c1])
        
        return result