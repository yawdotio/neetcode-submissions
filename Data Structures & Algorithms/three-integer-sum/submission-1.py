from typing import List

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []

        for i in range(len(nums) - 2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            # Pass the full list reference + the exact window [l, r]
            self.twoSum(nums, i + 1, len(nums) - 1, -nums[i], res, nums[i])

        return res

    def twoSum(
        self,
        nums: List[int],
        l: int,
        r: int,
        target: int,
        res: List[List[int]],
        first_val: int,
    ) -> None:
        while l < r:
            curr_sum = nums[l] + nums[r]
            if curr_sum == target:
                res.append([first_val, nums[l], nums[r]])
                l += 1
                r -= 1
                while l < r and nums[l] == nums[l - 1]:
                    l += 1
                while l < r and nums[r] == nums[r + 1]:
                    r -= 1
            elif curr_sum < target:
                l += 1
            else:
                r -= 1