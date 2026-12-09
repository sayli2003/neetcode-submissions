class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = {}
        columns = {}
        squares = {}

        for r in range(9):
            for c in range(9):
                val = board[r][c]

                if val == ".":
                    continue

                square = (r // 3) * 3 + (c // 3)

                if (val in rows.get(r, set()) or
                    val in columns.get(c, set()) or
                    val in squares.get(square, set())):
                    return False

                rows.setdefault(r, set()).add(val)
                columns.setdefault(c, set()).add(val)
                squares.setdefault(square, set()).add(val)

        return True