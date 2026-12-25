class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:

        candidate1 = candidate2 = None
        count1 = count2 = 0

        # First pass: Find potential candidates
        for num in nums:

            if num == candidate1:
                count1 += 1

            elif num == candidate2:
                count2 += 1

            elif count1 == 0:
                candidate1 = num
                count1 = 1

            elif count2 == 0:
                candidate2 = num
                count2 = 1

            else:
                count1 -= 1
                count2 -= 1

        # Second pass: Verify actual frequencies
        freq1 = freq2 = 0

        for num in nums:
            if num == candidate1:
                freq1 += 1
            elif num == candidate2:
                freq2 += 1

        result = []
        threshold = len(nums) // 3

        if freq1 > threshold:
            result.append(candidate1)

        if freq2 > threshold:
            result.append(candidate2)

        return result