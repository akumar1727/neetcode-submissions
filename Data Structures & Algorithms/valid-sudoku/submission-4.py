class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
    
        # #set for each box
        # # b1: r 0-2 c 0-2, b2: r 0-2
        # boxsets = [[set() for _ in range(3)] for _ in range(3)]
        # #set for each row
        # rowsets = [set() for _ in range(9)]
        # #set for each column
        # colsets = [set() for _ in range(9)]

        # print(boxsets)

        # for row in range(9):
        #     for col in range(9):
        #         if board[row][col]==".":
        #             continue
        #         if board[row][col] in rowsets[row]:
        #             return False
        #         rowsets[row].add(board[row][col])
        #         if board[row][col] in colsets[col]:
        #             return False
        #         colsets[col].add(board[row][col])
        #         if board[row][col] in boxsets[(row//3)][(col//3)]:
        #             return False
        #         boxsets[(row//3)][(col//3)].add(board[row][col])
        # return True

        rows = [0]*9
        cols = [0]*9
        boxes = [0]*9
        for row in range(9):
            for col in range(9):
                if board[row][col]==".":
                    continue
                if rows[row] & (1 << (int(board[row][col])-1)):
                    return False
                rows[row] |= (1 << (int(board[row][col])-1))
                if cols[col] & (1 << (int(board[row][col])-1)):
                    return False
                cols[col] |= (1 << (int(board[row][col])-1))
                if boxes[(row//3)*3+(col//3)] & (1 << (int(board[row][col])-1)):
                    return False
                boxes[(row//3)*3+(col//3)] |= (1 << (int(board[row][col])-1))
        return True
            



        