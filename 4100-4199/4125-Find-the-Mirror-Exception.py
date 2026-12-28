class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        s = set(nums)
        for v in s:
            rev = int(str(v)[::-1])
            if rev not in s:
                return v
        return -1