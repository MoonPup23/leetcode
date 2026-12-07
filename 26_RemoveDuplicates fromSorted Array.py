class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        second = 0
        for first in range(1, len(nums)):
            if nums[first] != nums[second]:
                second += 1
                nums[second] = nums[first]

        return second + 1


# Скорость О(n)
# Память О(1)