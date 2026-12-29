class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        from collections import Counter
        n = len(s)
        l = 0
        counts = Counter()
        bestLen = 0
        
        

        for r in range(n):     
            counts[s[r]] += 1
            while ((r - l) + 1) - (max(counts.values())) > k:
                counts[s[l]] -= 1
                l += 1
            
            bestLen = max(bestLen, (r - l) + 1)
        return bestLen
                