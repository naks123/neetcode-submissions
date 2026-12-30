class Solution:
    def minWindow(self, s: str, t: str) -> str:
        n = len(s)
        l = 0
        bestLen = float("inf")
        counts = Counter()
        countsT = Counter(t)
        res = ""
        have, need = 0, len(countsT)                # new

        for r in range(n):
            counts[s[r]] += 1
            if counts[s[r]] == countsT[s[r]]:       # new: just reached the target
                have += 1

            while have == need:                     # changed
                length = (r - l) + 1
                if length < bestLen:
                    bestLen = length
                    res = s[l:r + 1]
                counts[s[l]] -= 1
                if counts[s[l]] < countsT[s[l]]:    # new: just fell short
                    have -= 1
                l += 1
        return res