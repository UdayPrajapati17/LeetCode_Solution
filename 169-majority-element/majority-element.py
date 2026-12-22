class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        ct = {}
        for i in nums:
            if i in ct:
                ct[i]+=1
            else:
                ct[i] = 1
            
        return max(ct, key=ct.get)