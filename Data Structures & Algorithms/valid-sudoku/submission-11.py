class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        # create a defaultdict(set()) for rows and cols
        # iterate through both rows and cols
        # if row/col we're at is = '.', continue the loop
        # check if num we're at is in row[r], or col[c], or squares
            # if it is, return false
            # else add to the set
        # finish the loop and return true

        rows = defaultdict(set)
        cols = defaultdict(set)
        squares = defaultdict(set)

        for r in range(9):
            for c in range(9):
                number = board[r][c]
                if number == '.':
                    continue
                if (number in rows[r] or
                    number in cols[c] or
                    number in squares[r//3, c//3]
                    ):
                    return False
                rows[r].add(number)
                cols[c].add(number)
                squares[r//3, c//3].add(number)
        
        return True

        