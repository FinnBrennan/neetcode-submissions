class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        #buckets

        rows = [set() for x in range(9)]
        cols = [set() for x in range(9)]
        boxes = [set() for x in range(9)]
        
        for r in range(9):
            for c in range(9):
                
                num = board[r][c]
                if num == ".":
                    continue
                b = (r//3) + ((c//3) *3)


                if num in rows[r] or num in cols[c] or num in boxes[b]:
                    
                    return False 

                rows[r].add(num)
                cols[c].add(num)
                boxes[b].add(num)
        print(boxes[0])
        return True



        
