class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        level = x
        time = t
        while level < 100:
            cost = fastRate if level < 70 else slowRate
            if time < cost:
                break
            time -= cost
            level += 1

        return level