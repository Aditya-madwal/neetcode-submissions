
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        l = 1
        r = max(piles)

        def check_k(k):
            hours = 0

            for pile in piles:
                hours += (pile + k - 1) // k

            return hours <= h

        ans = r

        while l <= r:
            mid = (l + r) // 2

            if check_k(mid):
                ans = mid
                r = mid - 1
            else:
                l = mid + 1

        return ans
