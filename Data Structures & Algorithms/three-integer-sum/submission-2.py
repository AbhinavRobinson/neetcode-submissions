class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        def twoSum(l, t):
            r = []
            i, j = 0,1
            while i < j and j < len(l):
                s = l[i] + l[j]
                if s == t:
                    r.append([l[i],l[j]])
                    l.pop(i)
                    l.pop(j-1)
                    i,j = 0,1
                elif s < t and j < len(l)-1:
                    j+=1
                else:
                    i+=1
                    j=i+1
            return r
        nums = sorted(nums)
        result = []
        for i in range(len(nums)):
            matches = twoSum(nums[:i]+nums[i+1:], -nums[i])
            for m in matches:
                t = sorted(m+[nums[i]])
                if m and t not in result:
                    result.append(sorted(m+[nums[i]]))
        return result