class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        num = 0
        def sink(i,j,grid):
        
            if i < 0 or j < 0:
                return
            if i > len(grid) - 1 or j > len(grid[0]) - 1:
                return
            if grid[i][j] == "0":
                        return
            grid[i][j] = "0"
            print(i+1,j)
            sink(i+1,j,grid)
            sink(i-1,j,grid)
            sink(i,j+1,grid)
            sink(i,j-1,grid)
            return
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "1":
                    num+=1
                    sink(i,j,grid)
        return num
            