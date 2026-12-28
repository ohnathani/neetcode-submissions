class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:

        def concatenate(left, right):
            # Base case
            if right - left == 1:
                return [nums[left]]

            # Divide
            mid = (left + right) // 2

            # Conquer
            first = concatenate(left, mid)
            second = concatenate(mid, right)

            # Combine
            return first + second

        original = concatenate(0, len(nums))
        return original + original