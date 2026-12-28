class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        maxLen = 0
        nums = set(nums)
        for num in nums:
            length = 1
            if (num - 1) not in nums:
                curr = num
                while curr + 1 in nums:
                    length += 1
                    curr += 1
            maxLen = max(maxLen, length)
        return maxLen