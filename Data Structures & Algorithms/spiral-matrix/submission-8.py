class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        res = [] 
        ROWS = len(matrix)
        COLS = len(matrix[0])

        sc,sr = 0,0
        ec,er = COLS-1, ROWS-1

        while sc < ec and sr < er:
            stepsC = ec - sc
            stepsR = er - sr

            for k in range(stepsC):
                c = sc + k
                res.append(matrix[sr][c])
            for k in range(stepsR):
                r = sr + k
                res.append(matrix[r][ec])

            for k in range(stepsC):
                c = ec - k
                res.append(matrix[er][c])
            for k in range(stepsR):
                r = er-k
                res.append(matrix[r][sc])
            
            sc += 1
            sr += 1
            ec -= 1
            er -= 1

        if sr == er:
            for c in range(sc, ec + 1):
                res.append(matrix[sr][c])
        elif sc == ec:
            for r in range(sr, er + 1):
                res.append(matrix[r][sc])

            
         

        return res


