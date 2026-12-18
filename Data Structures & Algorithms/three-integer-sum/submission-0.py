class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()

        for pos, val in enumerate(nums):
            if pos > 0 and val == nums[pos - 1]:
                continue
            left, right = pos + 1, len(nums) - 1
            while left < right:
                threeSum = val + nums[left] + nums[right]

                if threeSum > 0:
                    right -= 1
                elif threeSum < 0:
                    left += 1
                else:
                    res.append([val, nums[left], nums[right]])
                    left += 1
                    while nums[left] == nums[left - 1] and left < right:
                        left += 1

        return res