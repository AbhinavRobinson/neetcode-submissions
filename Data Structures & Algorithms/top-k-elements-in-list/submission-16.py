class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        bucket = [[] for _ in range(len(nums)+1)]
        for num, count in freq.items():
            bucket[count].append(num)
            
        topK = []
        for i in range(len(nums), 0, -1):
            for num in bucket[i]:
                topK.append(num)
                k-=1
                if not k: return topK