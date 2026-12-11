class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row = -1
        col = -1
        numRows = len(matrix)
        numCols = len(matrix[0])
        low, high= 0, numRows 
        while low < high:
            mid = low + int((high-low) / 2)
            if (matrix[mid-1][-1] < target if mid > 0 else True) and matrix[mid][-1] >= target:
                row = matrix[mid]
                low, high = 0, len(row)
                while low < high:
                    mid = low + int((high-low)/2)
                    if row[mid] == target:
                        return True
                    elif row[mid] > target:
                        high = mid
                    else:
                        low = mid+1
                return False
            elif matrix[mid-1][-1] >= target:
                high = mid
            else:
                low = mid+1
        return False