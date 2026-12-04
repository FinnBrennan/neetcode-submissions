class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        

        rows = [set() for x in range(9)]
        cols = [set() for x in range(9)]
        bucket = [set() for x in range(9)]


        for r in range(9):
            for c in range(9): 

                num = board[r][c]
                if num == ".":
                    continue

                b = ((c //3) *3 ) + (r//3)

                if num in rows[r] or  num in cols[c] or  num in bucket[b]:
                    return False 
                rows[r].add(num)
                cols[c].add(num)
                bucket[b].add(num)
        return True 