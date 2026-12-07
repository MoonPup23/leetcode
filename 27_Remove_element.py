class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        second = 0
        for first in range(len(nums)):
            if nums[first] != val:
                nums[second] = nums[first]
                second += 1

        return second

# Скорость О(n)
# Память О(1)
