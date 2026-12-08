class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        h=set(nums)
        l=0
        for n in nums:
            if n-1 not in h:
                le=1
                while n+le in h:
                    le+=1
                l=max(l,le)
        return l
        