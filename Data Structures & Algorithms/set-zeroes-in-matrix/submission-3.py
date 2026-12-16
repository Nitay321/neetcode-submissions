class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        ROWS, COLS = len(matrix), len(matrix[0])
        
        first_row = 1

        for c in range(COLS):
            if matrix[0][c] == 0:
                first_row = 0

        
        for r in range(1,ROWS):
            for c in range(COLS):
                if matrix[r][c] == 0:
                    matrix[r][0], matrix[0][c] = 0, 0

        for r in range(1,ROWS):
            if matrix[r][0] == 0:
                for c in range(COLS):
                    matrix[r][c] = 0

        for c in range(COLS):
            if matrix[0][c] == 0:
                for r in range(ROWS):
                    matrix[r][c] = 0

        if first_row == 0:
            for c in range(COLS):
                matrix[0][c] = 0
        
        
            


        