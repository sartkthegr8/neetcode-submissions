class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        n = len(nums)
        maj = n // 2
        hashmap = {}

        for num in nums:

            if num in hashmap:
                hashmap[num] += 1
            else:
                hashmap[num] = 1

            if hashmap[num] > maj:
                return num

        return 0