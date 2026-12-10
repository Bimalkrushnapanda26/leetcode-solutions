class Solution:
    def findMin(self, nums: list[int]) -> int:
        start=0
        end=len(nums)-1
        if(len(nums)==1):
            return nums[0]
        if(nums[start]<nums[end]):
            return nums[start]
        while(start<end):
            mid=(start+end)//2
            if(nums[start]<nums[mid]):
                start=mid
            else:
                end=mid
        return nums[start+1]