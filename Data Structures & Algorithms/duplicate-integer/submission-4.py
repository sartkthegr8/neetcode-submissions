class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashmap={}
        

        for i in range(len(nums)):
            k=nums[i]

            if k in hashmap:
                return True
            hashmap[k]=True
  
        return False   

        