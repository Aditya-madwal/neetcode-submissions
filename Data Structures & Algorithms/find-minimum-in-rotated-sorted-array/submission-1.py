class Solution:
    def findMin(self, nums: List[int]) -> int:
        # ans = float("inf")
        # for i in nums :
        #     ans = min(ans, i)
        # return ans
        n = len(nums)
        l = 0
        r = n - 1   

        ans = float("inf")

        while l <= r :
            mid = (l+r)//2

            if nums[mid] < nums[r] :
                ans = min(nums[mid], ans)
                r = mid - 1
            else :
                ans = min(nums[l], ans)
                l = mid + 1
            
        return ans
