class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        self.matrix = matrix
        self.row = len(self.matrix)
        self.col = len(self.matrix[0])
        self.prefix = [[0] for _ in range(self.row)]
        for i in range(self.row):
            pre_sum = 0
            for j in range(self.col):
                pre_sum += self.matrix[i][j]
                self.prefix[i].append(pre_sum)

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        sum = 0
        for i in range(row1, row2 + 1):
            sum += (self.prefix[i][col2 + 1] - self.prefix[i][col1])
        return sum

        


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)