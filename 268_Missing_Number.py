class Solution:
    def missingNumber(self, nums: list[int]) -> int:

        return (len(nums) * (len(nums) + 1) // 2) - (sum(nums))

# Сложность О(n)
# Память О(1)