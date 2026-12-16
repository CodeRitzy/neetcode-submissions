class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for i in range(len(matrix)):
            start = 0
            end = len(matrix[0]) - 1
            while start <= end:
                if matrix[i][(start + end) // 2] < target:
                    print(matrix[i][(start + end) // 2])
                    start = ((start + end) // 2) + 1
                    
                elif matrix[i][(start + end) // 2] > target:
                    print(matrix[i][(start + end) // 2])
                    end = ((start + end) // 2) - 1
                    
                else: return True
        return False