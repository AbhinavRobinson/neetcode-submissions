class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        def isValidRow(i, board):
            row = board[i]
            s = set(row)
            s.discard('.')
            u = []
            for x in row:
                if x != '.':
                    u.append(x)
            return len(s) == len(u)
        def isValidCol(j, board):
            col = [i[j] for i in board]
            s = set(col)
            s.discard('.')
            u = []
            for x in col:
                if x != '.':
                    u.append(x)
            return len(s) == len(u)
        def isValidSquare(si, sj, board):
            sq = []
            for i in range(3):
                for j in range(3):
                    sq.append((si*3+i, sj*3+j))
            s = set()
            for x in sq:
                if board[x[0]][x[1]] != '.':
                    s.add(board[x[0]][x[1]])
            u = []
            for x in sq:
                if board[x[0]][x[1]] != '.':
                    u.append(board[x[0]][x[1]])
            return len(s) == len(u)
        for i in range(len(board)):
            if not isValidRow(i, board) or not isValidCol(i, board):
                return False
        for i in range(3):
            for j in range(3):
                if not isValidSquare(i,j,board):
                    return False
        return True
        