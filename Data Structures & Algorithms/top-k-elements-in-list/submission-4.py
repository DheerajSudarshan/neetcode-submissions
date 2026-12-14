class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        s = list(dict(sorted(Counter(nums).items(), key = lambda x : x[1])).keys())
        return s[-k:]