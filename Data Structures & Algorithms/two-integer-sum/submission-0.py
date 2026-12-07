class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        scores = {}

        for i, num in enumerate(nums):
            a = scores.get(target - num)

            if a is not None:
                return [a, i]
            else:
                scores[num] = i