class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row_check = [set() for _ in range(9)]
        col_check = [set() for _ in range(9)]
        box_check = [set() for _ in range(9)]
        for i in range(9):
            for j in range(9):
                if board[i][j] == '.':
                    continue
                if board[i][j] in row_check[i]:
                    return False
                if board[i][j] in col_check[j]:
                    return False
                row_check[i].add(board[i][j])
                col_check[j].add(board[i][j])
            
                if board[i][j] in box_check[(i // 3) * 3 + j // 3]:
                    return False
                box_check[(i // 3) * 3 + j // 3].add(board[i][j])
        return True