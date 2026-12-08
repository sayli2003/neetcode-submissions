class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        z=0
        temp=1
        for num in nums:
            if num==0:
                z+=1
                if z>1:
                    return [0]*len(nums)
            else:
                temp*=num
        ans=[]
        for num in nums:
            if z==1:
                ans.append(temp if num==0 else 0)
            else:
                ans.append(temp//num)
        
        return ans