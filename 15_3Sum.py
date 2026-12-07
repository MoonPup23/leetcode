def n_15(nums:list[int])->list[list[int]]:
    nums.sort()
    res = set()
    for i in range(len(nums) - 2):
        seen = set()

        for j in range(i + 1, len(nums)):
            target = -nums[i] - nums[j] #c = -a-b
            if target in seen:
                res.add((nums[i],target, nums[j]))

            seen.add(nums[j])


    return [list(x) for x in res]

# скорость О(n^2)
# память О(n^2)


class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        res = []
        nums.sort()


        for i in range(len(nums)-2):
            if i > 0 and nums[i] == nums[i-1]:
                continue

            l = i + 1
            r = len(nums) - 1
            while l < r:
                target = nums[i] + nums[l] + nums[r]
                if target < 0:
                    l += 1
                elif target > 0:
                    r -= 1
                else:
                    res.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1

                    while l < r and nums[l] == nums[l-1]:
                        l += 1

                    while l < r and nums[r] == nums[r+1]:
                        r -= 1

        return res

#скорость О(n^2)
#память  О(n^2)