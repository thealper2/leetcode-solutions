class Solution:
    def minMergedInteger(self, nums: list[int]) -> int:
        n = len(nums)
        min_merged = float('inf')
        for i in range(0, n - 1, 2):
            merged = int(str(nums[i]) + str(nums[i + 1]))
            min_merged = min(min_merged, merged)

        return min_merged