class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)
        cols = len(matrix[0])

        


        for i in range(len(matrix)):
            low, high = 0, len(matrix[i]) - 1
            if matrix[i][-1] < target:
                continue

            while low <= high:
                mid = low + (high - low) // 2
                if matrix[i][mid] > target:
                    high = mid-1
                elif matrix[i][mid] < target:
                    low = mid + 1
                else:
                    return True

        return False

        