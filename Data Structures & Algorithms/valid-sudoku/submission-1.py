class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in range(9):
            cur_set = set()
            for col in range(9):
                char = board[row][col]
                if char == ".":
                    continue
                if char in cur_set: 
                    return False
                cur_set.add(char)
        for col in range(9):
            cur_set = set()
            for row in range(9):
                char = board[row][col]
                if char == ".":
                    continue
                if char in cur_set: 
                    return False
                cur_set.add(char)
        for sq in range(9):
            cur_set = set()
            for field in range(9):
                row = 3*(sq // 3) + field // 3
                col = 3*(sq % 3) + field % 3
                char = board[row][col]
                if char == ".":
                    continue
                if char in cur_set: 
                    return False
                cur_set.add(char)
        return True

