class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        self.row = len(matrix)
        self.col = len(matrix[0])
        self.prefix = [[0] * self.col for _ in range(self.row)]
        for i in range(self.row):
            pre_sum = 0
            for j in range(self.col):
                self.prefix[i][j] = matrix[i][j] + pre_sum
                pre_sum += matrix[i][j]
        
        for i in range(self.col):
            for j in range(1, self.row):
                self.prefix[j][i] += self.prefix[j - 1][i]
                

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        res = self.prefix[row2][col2]
        if row1 > 0:
            res -= self.prefix[row1 - 1][col2] 
        if col1 > 0:    
            res -= self.prefix[row2][col1 - 1]
        if row1 > 0 and col1 > 0:
            res += self.prefix[row1 - 1][col1 - 1]
        return res

# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)