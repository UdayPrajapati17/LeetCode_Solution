class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        unique = 0
        for n in nums:
            unique ^= n
        return unique
            