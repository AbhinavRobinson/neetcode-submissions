class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        a,b = (nums1, nums2) if len(nums1) < len(nums2) else (nums2,nums1)
        N,M = len(a), len(b)
        K = (N+M+1)//2
        lo,hi = 0, min(N,K)
        while lo < hi:
            n = (lo+hi) // 2
            m = K - n
            if m > 0 and b[m-1] > a[n]:
                lo = n+1
            else:
                hi = n
        n = lo
        m = K-n
        cur = a[n-1] if m == 0 or n > 0 and a[n-1] >= b[m-1] else b[m-1]
        if (N+M)%2:
            return cur
        nxt = a[n] if m == M or n < N and a[n] <= b[m] else b[m]
        return (cur+nxt)/2