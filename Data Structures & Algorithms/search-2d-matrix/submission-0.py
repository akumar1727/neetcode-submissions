class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        collen=len(matrix[0])
        rowlen =  len(matrix)
        def convertToGridIndices(index): #11
            row = index//collen #11/4=2
            col = index-row*collen #11-(2*4) = 3
            return row,col
        
        L = 0
        R = collen*rowlen - 1
        while L<=R:
            mid = ((R-L)//2)+L
            midrow,midcol = convertToGridIndices(mid)
            if matrix[midrow][midcol] < target:
                L = mid + 1
            elif matrix[midrow][midcol] > target:
                R = mid - 1
            else:
                return True
        return False


        