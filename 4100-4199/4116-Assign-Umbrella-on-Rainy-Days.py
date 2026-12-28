class Solution:
    def assignUmbrella(self, rain: list[int]) -> list[str]:
        alice = bob = 0
        alice_needs = bob_needs = False
        result = []

        n = len(rain)
        for i in range(n):
            if i < n - 1 and rain[i] == 1 and rain[i + 1] == 1:
                alice_needs = True
            else:
                alice_needs = False

            if rain[i] == 1:
                bob_needs = True
            else:
                bob_needs = False

            if alice_needs and bob_needs and alice == bob:
                result.append('Alice')
                alice += 1
            elif alice_needs and bob_needs and alice > bob:
                result.append('Bob')
                bob += 1
            elif alice_needs:
                result.append('Alice')
                alice += 1
            elif bob_needs:
                result.append('Bob')
                bob += 1
            else:
                result.append('None')
        
        return result