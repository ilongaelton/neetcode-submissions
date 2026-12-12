class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)
        cols = len(matrix[0])

        # Binary search for the possible row
        top, bottom = 0, rows - 1

        while top <= bottom:
            row = (top + bottom) // 2

            if target > matrix[row][-1]:
                # Target must be in a later row
                top = row + 1
            elif target < matrix[row][0]:
                # Target must be in an earlier row
                bottom = row - 1
            else:
                # Target is between the first and last values
                break

        # No valid row contains the target
        if top > bottom:
            return False

        row = (top + bottom) // 2

        # Binary search within the selected row
        left, right = 0, cols - 1

        while left <= right:
            mid = (left + right) // 2

            if target > matrix[row][mid]:
                left = mid + 1
            elif target < matrix[row][mid]:
                right = mid - 1
            else:
                return True

        return False


        
