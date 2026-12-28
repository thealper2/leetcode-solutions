class Solution:
    def countDominantElements(self, nums: list[int]) -> int:
        n = len(nums)
        count = 0
        for i in range(n):
            if i == 0 and n == 1:
                count += 1
            elif i == 0:
                if nums[0] >= nums[1]:
                    count += 1
            elif i == n - 1:
                if nums[n - 1] >= nums[n - 2]:
                    count += 1
            else:
                if nums[i] * 2 >= nums[i - 1] + nums[i + 1]:
                    count += 1
        return count