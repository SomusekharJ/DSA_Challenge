class NumMatrix:

    def __init__(self, matrix: list[list[int]]):
        rows = len(matrix)
        columns = len(matrix[0])
        self.prefix = [[0] * (columns + 1) for i in range(rows + 1)]
        for i in range(1,rows+1):
            for j in range(1,columns+1):
                self.prefix[i][j] = (
                    matrix[i-1][j-1]
                    + self.prefix[i-1][j]
                    + self.prefix[i][j-1]
                    - self.prefix[i-1][j-1])

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        r1 = row1 + 1
        c1 = col1 + 1
        r2 = row2 + 1
        c2 = col2 + 1
        return (self.prefix[r2][c2]
        - self.prefix[r1-1][c2]
        - self.prefix[r2][c1-1]
        + self.prefix[r1-1][c1-1])

# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)