class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans = []
        # Run code twice
        for i in range(2):
            # Append copied array to the end of current array
            for num in nums:
                ans.append(num)
        return ans
