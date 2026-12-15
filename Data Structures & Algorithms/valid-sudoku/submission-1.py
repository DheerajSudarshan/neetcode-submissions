class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows,columns,boxs = [[] for i in range(9)], [[] for i in range(9)], [[] for i in range(3)]
        for i in range(len(board)):
            rows[i] = board[i]
            for j in range(len(board[i])):
                columns[j].append(board[i][j])
                boxs[j//3].append(board[i][j])
            print(f"Iteration {i}")
            if (i+1)%3 == 0:
                for k in range(len(boxs)):
                    j = [x for x in boxs[k] if x!='.']
                    if len(j) == len(set(j)):
                        continue
                    else:
                        return False
                boxs = [[] for i in range(3)]
        for i in range (len(rows)):
            j = [x for x in rows[i] if x!='.']
            k = [x for x in columns[i] if x!='.']
            if len(j) == len(set(j)) and len(k) == len(set(k)):
                continue
            else:
                return False
        return True