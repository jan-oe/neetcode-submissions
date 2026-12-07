class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        print(board)
        for row in range(9):
            cur_list = []
            for col in range(9):
                char = board[row][col]
                print(char)
                if char == ".":
                    continue
                if char in cur_list: 
                    return False
                cur_list.append(char)
        for col in range(9):
            cur_list = []
            for row in range(9):
                char = board[row][col]
                print(char)
                if char == ".":
                    continue
                if char in cur_list: 
                    return False
                cur_list.append(char)
        for sq in range(9):
            cur_list = []
            for field in range(9):
                row = 3*(sq // 3) + field // 3
                col = 3*(sq % 3) + field % 3
                char = board[row][col]
                print(char)
                if char == ".":
                    continue
                if char in cur_list: 
                    return False
                cur_list.append(char)
        return True

