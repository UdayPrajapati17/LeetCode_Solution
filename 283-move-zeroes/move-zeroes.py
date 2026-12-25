class Solution(object):
    def moveZeroes(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        
        n = len(nums)
        for i in range(n):
            if nums[i] == 0:
                nums.append(0)
                nums.remove(nums[i])
                n = n- 1
        print(nums)