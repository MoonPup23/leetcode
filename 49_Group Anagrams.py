from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        d = defaultdict(list)

        for w in strs:
            key = "".join(sorted(w))
            d[key].append(w)

        return list(d.values())

# Скорость О(n * mlog m)
# Память О(n * m)
