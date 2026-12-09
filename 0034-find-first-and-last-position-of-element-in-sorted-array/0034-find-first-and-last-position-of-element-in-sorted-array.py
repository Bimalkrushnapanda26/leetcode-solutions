class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        if len(nums)==0:
            return [-1,-1]
        first=self.lowerBound(nums,target)
        second=self.upperBound(nums,target)
        if(nums[-1]<target or nums[0]>target or nums[first]!=target):
            return [-1,-1]
        return [first,second]

    def lowerBound(self,nums:list[int],target: int)-> int:
        start=0
        end=len(nums)-1
        mid=0
        ans=0
        while(start<=end):
            mid=(start+end)//2
            if(nums[mid]>=target):
                end=mid-1
                ans=mid
            else:
                start=mid+1
        return ans
    
    def upperBound(self,nums:list[int],target:int)->int:
        start=0
        end=len(nums)-1
        mid=0
        ans=0
        while(start<=end):
            mid=(start+end)//2
            if(nums[mid]<=target):
                ans=mid
                start=mid+1
            else:
                end=mid-1
        return ans
