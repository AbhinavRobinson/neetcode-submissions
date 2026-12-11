class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqk = {}
        for num in nums:
            if num in freqk:
                freqk[num] += 1
            else:
                freqk[num] = 1
        pairs = [list(i) for i in freqk.items()]
        pairs.sort(key = lambda x : x[1])
        pairs = pairs[::-1]
        return [i for i,v in pairs[:k]]
