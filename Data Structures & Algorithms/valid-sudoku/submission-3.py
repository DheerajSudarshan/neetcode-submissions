class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rowCounter = {}
        columnCounter = [{} for i in range(9)]
        boxCounter = [{} for i in range (3)]

        for i in range(len(board)):
            row = board[i]
            rowCounter = {}
            for j in range(len(row)):
                ele = row[j]
                if ele != '.':
                    rowCounter[ele] = 1 + rowCounter.get(ele,0) 
                    columnCounter [j][ele] = 1 + columnCounter[j].get(ele,0)
                    boxCounter [j//3][ele] = 1 + boxCounter[j//3].get(ele,0)
                    if rowCounter[ele] > 1 or columnCounter [j][ele] > 1 or boxCounter [j//3][ele] > 1:
                        return False
            if (i+1) % 3 == 0:
                boxCounter = [{} for i in range (3)]
        return True
            