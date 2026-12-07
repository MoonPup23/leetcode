from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return sorted(s) == sorted(t)

# Скорость О(n * log n)
# Память О(n)

class Solution1:
    def isAnagram(self, s: str, t: str) -> bool:
        return Counter(s) == Counter(t)

# Скорость О(n)
# Память О(1)