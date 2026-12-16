class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashMap = {}

        for pos, val in enumerate(nums):
            comp = target - val

            if val in hashMap:
                return [hashMap[val], pos]
            else:
                hashMap[comp] = pos