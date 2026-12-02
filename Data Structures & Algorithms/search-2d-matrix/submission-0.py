class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if target < matrix[0][0] or target > matrix[-1][-1]:
            return False
        
        m= len(matrix)-1
        n= len(matrix[0])

        while m>=0:
            if matrix[m][0]>target:
                m-=1
                continue
            left = 0
            right = n-1
            while left<=right:
                mid = (left+right)//2
                if matrix[m][mid]==target:
                    return True
                elif matrix[m][mid]<target:
                    left = mid+1
                else:
                    right = mid-1
            return False

        return False
