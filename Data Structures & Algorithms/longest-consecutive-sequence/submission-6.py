class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        maxLen = 0
        if not len(nums):
            return 0
        for i in nums:
            if i-1 not in nums:
                length = 1
                while i+length in nums:
                    length+=1
                maxLen = max(maxLen,length)
        return maxLen
            