class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        #First of all we have to do the Transpose of the matrix:
        n=len(matrix)
        for i in range(n):
            for j in range(n):
                if(i<=j):
                    continue
                else:
                    matrix[i][j],matrix[j][i]=matrix[j][i],matrix[i][j]
        for i in range(n):
            start=0
            end=n-1
            while(start<end):
                matrix[i][start],matrix[i][end]=matrix[i][end],matrix[i][start]
                start+=1
                end-=1
        