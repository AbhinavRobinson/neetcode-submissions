class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        def inRow(row, col, board):
            for val in range(9):
                if col != val and board[row][col] == board[row][val]:
                    return True
            return False
        def inCol(row, col, board):
            for val in range(9):
                if row != val and board[row][col] == board[val][col]:
                    print(row,col,val,"col")
                    return True
            return False
        def inSqr(row, col, board):
            group_row = row//3
            group_col = col//3
            for i in range(group_row*3, group_row*3+3):
                for j in range(group_col*3, group_col*3+3):
                    if (row != i or col != j) and board[row][col] == board[i][j]:
                        print(row,col,i,j,"sqr")
                        return True
            return False
        for row in range(9):
            for col in range(9):
                if not board[row][col].isdigit():
                    continue
                if inRow(row, col, board) or inCol(row, col, board) or inSqr(row, col, board):
                    return False
        return True