class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(len(board)):
            l=[]
            for j in board[i]:
                if j.isalnum() is False:
                    continue
                if j in l:
                    return False
                else:
                    l.append(j)
        for j in range(len(board)):
            l=[]
            for i in range(len(board[0])):
                if board[i][j].isalnum() is False:
                    continue
                if board[i][j] in l:
                    return False
                else:
                    l.append(board[i][j])
        for i in range(0,len(board),3):
            for j in range(0,len(board),3):
                l=[]
                for row in board[i:i+3]:
                    l+=row[j:j+3]
                l=[x for x in l if x!='.']
                if len(l)!=len(set(l)):
                    return False
        return True