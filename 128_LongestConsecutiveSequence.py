class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        seen = set(nums)
        max_count = 0
        for i in seen:
            if i - 1 not in seen:
                x = i
                while x + 1 in seen:
                    x += 1
                max_count = max(max_count, x - i + 1)

        return max_count
# Скорость О(n) каждую послед. проходим 1 раз => 0(n)
# Память О(n)