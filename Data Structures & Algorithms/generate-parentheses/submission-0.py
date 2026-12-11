class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []
        def rparm(s, n, m):
            print(s,n,m)
            if n == 0 and m == 0:
                return result.append(s)
            if n > 0 and m == 0:
                return rparm(s+'(', n-1, m-1)
            if n == 0 and m < 0:
                return rparm(s+')', n, m+1)
            rparm(s+'(',n-1,m-1)
            rparm(s+')',n,m+1)
        rparm('(',n-1,-1)
        return result
        