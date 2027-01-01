class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        n=len(matrix)
        m=len(matrix[0])
        l=0
        r=len(matrix)*len(matrix[0])-1
        while l<=r:
            mid=l+(r-l)//2
            if matrix[mid//m][mid%m]==target:
                return True
            elif matrix[mid//m][mid%m]>target:
                r=mid-1
            else:
                l=mid+1
        return False
        