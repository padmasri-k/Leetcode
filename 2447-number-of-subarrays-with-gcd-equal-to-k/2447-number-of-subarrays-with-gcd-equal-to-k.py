from math import gcd
class Solution:
    def subarrayGCD(self, nums: list[int], k: int) -> int:
        n=len(nums)
        count = 0
        for i in range(0,n+1):
             g=0
             for j in range(i,n):
                g=gcd(g,nums[j])
                if g==k:
                    count += 1
        return count
