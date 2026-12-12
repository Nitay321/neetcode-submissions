class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        
        def rotate_by_size(start,end):
            n = end - start + 1
            if n > 1:
                for k in range(n - 1):
                    top_left = matrix[start][start + k]
                    
                    matrix[start][start + k] = matrix[end - k][start]
                    
                    matrix[end - k][start] = matrix[end][end - k]
                    
                    matrix[end][end - k] = matrix[start + k][end]
                    
                    matrix[start + k][end] = top_left

                rotate_by_size(start + 1, end - 1)

        rotate_by_size(0,len(matrix)-1)

            
        