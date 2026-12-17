class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        if h == len(piles): return max(piles)
        i, j = 1, max(piles)
        res = max(piles)
        while i <= j:
            mid = (i + j) // 2
            track = 0
            for p in piles:
               track += math.ceil(p / mid)
            if track <= h:
                j = mid - 1
                res = min(res,mid)
            else:
                i = mid + 1
            
            
        return res