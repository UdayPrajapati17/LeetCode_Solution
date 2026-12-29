class Solution(object):
    def searchMatrix(self, matrix, target):
        """
        :type matrix: List[List[int]]
        :type target: int
        :rtype: bool
        """
        rows = len(matrix)
        col= len(matrix[0])
        st= 0
        end =(rows*col)-1

        while st <=end:
            mid = (st + end) // 2
            val = matrix[mid//col][mid%col]

            if val ==target:
                return True
            elif val<target:
                st = mid + 1
            else:
                end = mid - 1
        else: 
            return False