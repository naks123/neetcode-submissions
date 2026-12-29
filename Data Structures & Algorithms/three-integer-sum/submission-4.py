class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        res = []
        for i in range(len(nums)):
            j, k = i + 1, len(nums) - 1
            target = -nums[i]
            if i != 0 and nums[i - 1] == nums[i]:
                continue 
            while j < k:
                if nums[j] + nums[k] < target:
                    j += 1
                elif nums [j] + nums[k] > target:
                    k -= 1
                else:
                    res.append([nums[i], nums[j], nums[k]])
                    j += 1
                    k -= 1 
                    while j < k and nums[j] == nums[j - 1]:
                        j += 1
        return res
