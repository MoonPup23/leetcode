class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        for i in range(len(nums1) -m):
            nums1.pop()
        for i in range(n):
            nums1.append(nums2[i])

        nums1.sort()

# Скорость О(n+m)
# Память О(n+m)
