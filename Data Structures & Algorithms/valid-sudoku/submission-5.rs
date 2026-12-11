impl Solution {
    pub fn is_valid_sudoku(board: Vec<Vec<char>>) -> bool {
        let mut rows = vec![HashSet::<char>::new(); 9];
        let mut cols = vec![HashSet::<char>::new(); 9];
        let mut sqrs = vec![HashSet::<char>::new(); 9];

        for row in 0..9 {
            for col in 0..9 {
                let cell = board[row][col];

                if cell == '.' {
                    continue;
                }

                let sqr = (row/3) * 3 + col/3;

                if !rows[row].insert(cell) 
                || !cols[col].insert(cell)
                || !sqrs[sqr].insert(cell) {
                    return false;
                }

                rows[row].insert(cell);
                cols[col].insert(cell);
                sqrs[sqr].insert(cell);
            }
        }

        return true;
    }
}
