class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)
        current = list(nums)
        for _ in range(k):
            updated = current[:]
            for i in range(n):
                if i > 0 and current[i] > current[i - 1]:
                    updated[i] += 1
                if i < n - 1 and current[i] <= current[i + 1]:
                    updated[i] -= 1
            current = updated
        return current