from collections import Counter


class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        counts = Counter(word)
        total = 0
        for ch, lim in zip(chars, limits):
            total += min(counts.get(ch, 0), lim)
        return total