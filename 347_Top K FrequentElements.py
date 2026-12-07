from collections import Counter

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        count = Counter(nums)
        return [i[0] for i in count.most_common(k)]


# Скорость О(n + m * log k)
# Память О(m)