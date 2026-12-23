class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        prf = [1] * len(nums)
        sfx = [1] * len(nums)
        result = [1] * len(nums)
        res=1
        rs=1
        for i in range(len(nums)):
            prf[i]=res
            res*=nums[i]

        
         
        for i in range(len(nums)-1, -1, -1):      
            sfx[i]=rs
            rs*=nums[i]    

        for i in range(len(nums)):
           result[i]=prf[i]*sfx[i]

        return result
        

        