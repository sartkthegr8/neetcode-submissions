class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        arr=[0]*26
        for i in range(len(s)):
            index = ord(s[i]) - ord('a')
            arr[index]=arr[index] + 1


        for i in range(len(t)):
            index = ord(t[i]) - ord('a')
            arr[index]=arr[index] - 1

        for i in range(len(arr)):
            if arr[i]!=0:
                return False   

        return True