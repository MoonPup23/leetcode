from collections import Counter

class Solution:
    def firstUniqChar(self, s: str) -> int:
        new_s = Counter(s)
        for num , val in enumerate(s):
            if new_s[val] == 1:
                return num

        return -1

# Скорость О(n)
# Память О(1)