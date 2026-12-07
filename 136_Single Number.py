class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        seen = set()
        for i in nums:
            if i not in seen:
                seen.add(i)
            else:
                seen.remove(i)

        return seen.pop()

# Скорость О(n)
# Память О(n)


class Solution1:
    def singleNumber(self, nums: list[int]) -> int:
        res = 1
        for num in nums:
            res ^= num

        return  res


# Скорость О(n)
# Память О(1)