class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        prf = [1] * len(nums)
       
       
        pf=1
        sx=1
        for i in range(len(nums)):
            prf[i]=pf
            pf*=nums[i]

        
         
        for i in range(len(nums)-1, -1, -1):      
            prf[i]*=sx
            sx*=nums[i]    

        

        return prf
        

        