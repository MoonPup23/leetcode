class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        seen = {}

        for i, num in enumerate(nums):
            if num in seen and abs(seen[num] - i) <= k:
                return True

            seen[num] = i

        return False

# Скорость О(n)
# Память О(n)