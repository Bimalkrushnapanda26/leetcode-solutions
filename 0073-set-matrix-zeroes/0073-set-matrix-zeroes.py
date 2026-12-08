class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        temp=[]
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if(matrix[i][j]==0):
                    temp.append([i,j])

        for arr in temp:
            for i in range(len(matrix)):
                matrix[i][arr[1]]=0
            for j in range(len(matrix[0])):
                matrix[arr[0]][j]=0
        