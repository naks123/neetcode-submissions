class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import Counter
        res = []
        counts = Counter(nums)
        n = len(nums) + 1
        buckets = [[] for _ in range(n)]
        for num, count in counts.items():
            buckets[count].append(num)
        for i in range(len(nums), 0, -1):
            for num in buckets[i]:
                res.append(num)
                if len(res) == k:
                    return res
        

