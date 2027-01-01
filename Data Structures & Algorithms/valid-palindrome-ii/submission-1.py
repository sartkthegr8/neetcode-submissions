class Solution:
    def validPalindrome(self, s: str) -> bool:
       def checkPalin(l,r,s):
            while(l<r):
              if s[l]!=s[r]:
                return False
              l+=1
              r-=1
            return True    

       l=0
       r=len(s)-1
       while(l<r):
            if s[l]!=s[r]:
                return (checkPalin(l+1,r,s) or
                        checkPalin(l,r-1,s))
            l+=1
            r-=1   
       return True         
