class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1] * len(nums)
        suffix = [1] * len(nums)
        p,s = 1, len(nums) - 2
        while p < len(nums) and s >= 0:
            prefix[p] = nums[p-1] * prefix [p-1] 
            suffix[s] = nums[s+1] * suffix [s+1] 
            p+=1
            s-=1
        
        res = [1] * len(nums)
        for i in range(len(nums)):
            res[i] = prefix[i] * suffix[i]
        return res