class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        seen = {}

        for i, num in enumerate(nums):
            complementement = target - num

            if complementement in seen:
                return [seen[complementement], i]

            seen[num]= i

        return []