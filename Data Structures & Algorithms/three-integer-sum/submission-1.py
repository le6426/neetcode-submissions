class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()

        for pos, val in enumerate(nums):
            if pos > 0 and nums[pos] == nums[pos - 1]:
                continue
                
            l, r = pos + 1, len(nums) - 1

            while l < r:
                threeSum = val + nums[l] + nums[r]

                if threeSum > 0:
                    r -= 1
                elif threeSum < 0:
                    l += 1
                else:
                    res.append([val, nums[l], nums[r]])
                    l += 1
                    while nums[l] == nums[l - 1] and l < r:
                        l += 1
        
        return res