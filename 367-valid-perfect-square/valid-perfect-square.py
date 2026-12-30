class Solution(object):
    def isPerfectSquare(self, num):
        """
        :type num: int
        :rtype: bool
        """
        st = 0
        end = num
        while st <= end:
            mid = (st+end)//2
            if mid*mid == num:
                return True
            elif mid*mid<num:
                st = mid+1
            elif mid*mid>num:
                end = mid - 1
        else :
            return False
