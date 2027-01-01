class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        x=0
        for i in range(len(matrix)):
            if matrix[i][-1]<target:
                x+=1
        if len(matrix)<=x:
            return False
        l=0
        r=len(matrix[0])-1
        print(x)
        while l<=r:
            mid=l+(r-l)//2
            if matrix[x][mid]==target:
                return True
            elif matrix[x][mid]>target:
                r=mid-1
            else:
                l=mid+1
        return False
        