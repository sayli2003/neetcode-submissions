class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        scores = {}
        for i, num in enumerate(nums):
            if scores.get(num) is None:
                scores[num] = i
            else:
                return True
        return False
            
        