class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l, r = 0, len(matrix)

        while l < r:
            mid = (l+r)//2
            if matrix[mid][0] > target:
                r = mid
            else:
                l = mid+1
        # 
        ind = l-1
        l, r = 0, len(matrix[0])-1

        while l < r:
            mid = (l+r)//2
            if matrix[ind][mid] >= target:
                r = mid
            else:
                l = mid+1
        return matrix[ind][l] == target