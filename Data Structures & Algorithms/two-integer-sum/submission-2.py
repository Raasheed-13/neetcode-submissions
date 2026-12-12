class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        i,j=0,1
        while(i<len(nums) and j<len(nums)):
            if nums[i]+nums[j]==target and i!=j:
                return [i,j]
            elif i==j or j==len(nums)-1:
                i+=1
                j=i+1
            else:
                j+=1