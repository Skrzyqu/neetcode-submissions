class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        values = {}
        for id, value in enumerate(nums):
            diff = target - value
            if diff in values:
                return [values[diff], id]
            values[value] = id