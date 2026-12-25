class Solution(object):
    def getConcatenation(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        ans = []
        j = 0
        for i in range((len(nums)*2)):
            if i==len(nums):
                j=0
            
            ans.append(nums[j])
            j+=1
        return ans
      