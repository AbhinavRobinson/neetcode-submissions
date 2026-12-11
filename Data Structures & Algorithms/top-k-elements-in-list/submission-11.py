class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = [[] for i in range(len(nums)+1)]
        for n,c in Counter(nums).items():
            freq[c].append(n)
        res = []
        for i in range(len(freq)-1, 0, -1):
            for values in freq[i]:
                res.append(values)
                if len(res) == k:
                    return res
        # ans, count = [],k
        # print(f)
        # for i in range(len(f))[::-1]:
        #     if count > 0:
        #         ans.append(f[i][0])
        #         count-=1
        # return ans
        # return [i for i,_ in sorted(list(Counter(nums).items()),key = lambda x : x[1], reverse = True)[:k]]
        # freqk = {}
        # for num in nums:
        #     if num in freqk:
        #         freqk[num] += 1
        #     else:
        #         freqk[num] = 1
        # pairs = [list(i) for i in freqk.items()]
        # pairs.sort(key = lambda x : x[1])
        # pairs = pairs[::-1]
        # return [i for i,v in pairs[:k]]
