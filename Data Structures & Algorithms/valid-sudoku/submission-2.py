class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        columns = defaultdict(set)
        boxes = defaultdict(set)

        for r in range(len(board)):
            for c in range(len(board)):
                elem = board[r][c]
                if elem == ".":
                    continue
                b = (3*(c//3)) + (r//3)
                if elem in rows[r] or  elem in columns[c] or  elem in boxes[b]:
                    return False
                rows[r].add(elem)
                columns[c].add(elem)
                boxes[b].add(elem)
        return True
