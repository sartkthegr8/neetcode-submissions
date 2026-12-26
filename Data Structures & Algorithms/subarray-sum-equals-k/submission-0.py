class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:

        hashmap = {0: 1}
        prefix_sum = 0
        count = 0

        for num in nums:

            prefix_sum += num

            remaining = prefix_sum - k

            if remaining in hashmap:
                count += hashmap[remaining]

            hashmap[prefix_sum] = hashmap.get(prefix_sum, 0) + 1

        return count