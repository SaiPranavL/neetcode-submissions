class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        i,n=0,len(nums)
        while(i<n):
            for j in range(i+1,len(nums)):
                if nums[j]==target-nums[i]:
                    return[i,j]
            i+=1
        return[-1,-1]