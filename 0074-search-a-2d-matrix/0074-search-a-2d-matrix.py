class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        row=len(matrix)
        col=len(matrix[0])
        start=0
        end=col*row-1
        temp=[]
        while(start<=end):
            mid=(start+end)//2
            temp=[mid//col,mid%col]
            if(matrix[temp[0]][temp[1]]==target):
                return True
            elif(matrix[temp[0]][temp[1]]>target):
                end=mid-1
            else:
                start=mid+1
        return False
