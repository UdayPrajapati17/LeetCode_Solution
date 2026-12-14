class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        greater = 0
        for i in accounts:
            sum = 0
            for j in range(len(i)):
                sum += i[j]
                if greater<=sum:
                    greater = sum
        return greater