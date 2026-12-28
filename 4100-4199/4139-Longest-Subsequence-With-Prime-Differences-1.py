class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        n = len(nums)

        def is_prime(k):
            if k < 2:
                return False

            i = 2
            while i * i <= k:
                if k % i == 0:
                    return False
                i += 1
            return True

        primes = [is_prime(d) for d in range(n)]

        dp = [1] * n
        for i in range(n):
            for j in range(i):
                if primes[i - j]:
                    if dp[j] + 1 > dp[i]:
                        dp[i] = dp[j] + 1
        
        return max(dp)