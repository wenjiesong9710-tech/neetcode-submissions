class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for char in strs:
            sortS = ''.join(sorted(char))
            res[sortS].append(char)
        return list(res.values())   