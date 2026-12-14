class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        a = { (target - nums[i]) : i for i in range(len(nums)) }   
     
        print(a)

        for i in range(len(nums)):
            if nums[i] in a.keys() and i != a[nums[i]]:
                return [i,a[nums[i]]]