class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for i in nums:
            count[i] = 1 + count.get(i, 0)
        
        arr = sorted(count.items(), key=lambda x: x[1])

        res = []
        while len(res) < k:
            res.append(arr.pop()[0])
        return res