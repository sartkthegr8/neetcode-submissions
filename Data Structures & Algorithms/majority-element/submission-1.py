class Solution:
    def majorityElement(self, nums: List[int]) -> int:
       
        n=len(nums)
        maj=n//2
        hash = defaultdict(int)
        

        for i in nums :
            
            hash[i]=hash[i]+1
            
            if hash[i] > maj:
                return i

               
              

            

            

        return 0



            


        