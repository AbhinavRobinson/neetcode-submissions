class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        lo, hi = 0, len(matrix)
        while lo < hi:
            mid = (lo+hi) // 2
            if matrix[mid][-1] >= target:
                if mid == 0 or matrix[mid-1][-1] < target:
                    cur = mid
                    lo,hi = 0, len(matrix[cur])
                    while lo < hi:
                        mid = (lo+hi) // 2
                        if matrix[cur][mid] < target:
                            lo = mid+1
                        else:
                            hi = mid 
                    if lo < len(matrix[cur]) and matrix[cur][lo] == target:
                        return True
                    return False
                else:
                    hi = mid
            else:
                lo = mid+1
        return False