class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        low_row, high_row = 0, len(matrix) - 1

        row = -1
        while low_row <= high_row:
            guess_row = (low_row + high_row) // 2

            if target >= matrix[guess_row][0] and target <= matrix[guess_row][len(matrix[0]) - 1]:
                row = guess_row
                break
            elif target < matrix[guess_row][0]:
                high_row = guess_row - 1
            else:
                low_row = guess_row + 1
        
        if row == -1:
            return False
        
        L, R = 0, len(matrix[0]) - 1

        while L <= R:
            M = (L+R)//2

            if target == matrix[row][M]:
                return True
            if target < matrix[row][M]:
                R = M - 1
            else:
                L = M + 1

        return False