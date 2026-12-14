class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]: 
        a = dict()
        for i in strs:
            b = tuple(sorted(Counter(i).items()))
            if a.get(b):
                a[b].append(i)
            else:
                a[b] = [i]
        return list(a.values())