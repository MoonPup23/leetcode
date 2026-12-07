class Solution:
    def isHappy(self, num: int) -> bool:
        seen = set()

        while num != 1:
            if num in seen:
                return False

            seen.add(num)
            num = sum(int(i) ** 2 for i in str(num))


        return True

# Скорость О(log n)
# Память О(log n)