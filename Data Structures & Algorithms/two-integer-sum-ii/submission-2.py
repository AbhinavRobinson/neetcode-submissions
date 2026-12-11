class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i,j = 0,1
        while i < j < len(numbers):
            s = numbers[i] + numbers[j]
            if s == target:
                return [i+1,j+1]
            elif s < target and j < len(numbers)-1:
                j+=1
            else:
                i+=1
                j=i+1
        return []
