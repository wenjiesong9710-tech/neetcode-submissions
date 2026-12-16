class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for num in nums:
            count[num] = 1 + count.get(num, 0)
        
        arr = []
        for num, cnt in count.items(): #.items() 会把字典里每一对"键值对"都取出来，这里 num 是数字，cnt 是它的出现次数。
            arr.append([cnt, num]) 
        arr.sort()

        res = []
        while len(res) < k:
            res.append(arr.pop()[1])
        return res
